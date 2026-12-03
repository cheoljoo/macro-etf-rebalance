"""Monthly backtest of every strategy at every rebalancing frequency."""

import datetime as dt
import math
import statistics

from . import config, schema


def add_months(month, count):
    year, number = int(month[:4]), int(month[5:7])
    total = year * 12 + number - 1 + count
    return f"{total // 12:04d}-{total % 12 + 1:02d}"


def filled(series, first, last):
    """A value for every month from first to last; a month without a figure keeps the previous one."""
    out, value, month = {}, None, first
    while month <= last:
        value = series.get(month, value)
        if value is not None:
            out[month] = value
        month = add_months(month, 1)
    return out


def classify(indpro, cpi, month):
    """The regime known at the end of month, or None while there is not enough history."""
    data = add_months(month, -config.PUBLICATION_LAG)
    before = add_months(data, -config.MOMENTUM_MONTHS)
    needed = [data, before, add_months(data, -12), add_months(before, -12)]
    if any(m not in indpro or m not in cpi for m in needed):
        return None
    yoy = lambda s, m: (s[m] / s[add_months(m, -12)] - 1) * 100
    growth, growth_before, inflation, inflation_before = yoy(indpro, data), yoy(indpro, before), yoy(cpi, data), yoy(cpi, before)
    direction = ("up" if growth > growth_before else "down", "up" if inflation > inflation_before else "down")
    regime = next(key for key, info in config.REGIMES.items() if info[1:3] == direction)
    return (data, growth, growth_before, inflation, inflation_before, regime)


def inverse_volatility(prices, months, index, codes):
    """Weights proportional to 1 / volatility of the last VOL_WINDOW monthly returns, using nothing after months[index]."""
    if index < config.VOL_WINDOW:
        return None
    inverse = {}
    for code in codes:
        window = [prices[code][months[i]] / prices[code][months[i - 1]] - 1 for i in range(index - config.VOL_WINDOW + 1, index + 1)]
        deviation = statistics.stdev(window)
        if not deviation:
            return None
        inverse[code] = 1 / deviation
    total = sum(inverse.values())
    return {code: value / total for code, value in inverse.items()}


def target(strategy, prices, months, index, regimes):
    kind, weights = config.STRATEGIES[strategy][1], config.STRATEGIES[strategy][4]
    if kind == "regime":
        return weights[regimes[months[index]][-1]]
    if kind == "invvol":
        return inverse_volatility(prices, months, index, list(weights[""]))
    return weights[""]


def simulate(prices, months, regimes, strategy, every, start):
    """Buy the target at the end of months[start]; rebalance every 'every' months (0: never). Returns values, events, final weights."""
    weights = target(strategy, prices, months, start, regimes)
    cost = config.INITIAL_VALUE * config.COST_RATE
    holding = {code: (config.INITIAL_VALUE - cost) * w for code, w in weights.items()}
    values = [sum(holding.values())]
    events = [(months[start], 50.0, cost, 1, {code: (0.0, w) for code, w in weights.items()})]
    for index in range(start + 1, len(months)):
        for code in holding:
            holding[code] *= prices[code][months[index]] / prices[code][months[index - 1]]
        value = sum(holding.values())
        # no rebalance in the last month: nothing would follow it
        if every and (index - start) % every == 0 and index < len(months) - 1:
            before = {code: amount / value for code, amount in holding.items()}
            after = target(strategy, prices, months, index, regimes)
            codes = sorted(set(before) | set(after))
            traded = sum(abs(after.get(c, 0) - before.get(c, 0)) for c in codes)
            cost = value * traded * config.COST_RATE
            value -= cost
            holding = {code: value * w for code, w in after.items()}
            events.append((months[index], traded / 2 * 100, cost, 0, {c: (before.get(c, 0.0), after.get(c, 0.0)) for c in codes}))
        values.append(value)
    total = sum(holding.values())
    return values, events, {code: amount / total for code, amount in holding.items()}


def drawdowns(values):
    peak, out = config.INITIAL_VALUE, []
    for value in values:
        peak = max(peak, value)
        out.append((value / peak - 1) * 100)
    return out


def yearly(months, values):
    """[(year, return %, months in it)]; the first value belongs to the purchase month and carries only its cost."""
    out, base = [], config.INITIAL_VALUE
    for index in range(1, len(values)):
        year = months[index][:4]
        if index + 1 == len(values) or months[index + 1][:4] != year:
            count = sum(1 for m in months[1:index + 1] if m[:4] == year)
            out.append((int(year), (values[index] / base - 1) * 100, count))
            base = values[index]
    return out


def cagr(values):
    return ((values[-1] / config.INITIAL_VALUE) ** (12 / (len(values) - 1)) - 1) * 100


def metrics(months, values, events, cpi, rates):
    returns = [values[i] / values[i - 1] - 1 for i in range(1, len(values))]
    excess = [r - rates.get(months[i], 0) / 1200 for i, r in enumerate(returns, 1)]
    years = len(returns) / 12
    deviation = statistics.stdev(excess)
    downside = math.sqrt(sum(min(x, 0) ** 2 for x in excess) / len(excess))
    falls = drawdowns(values)
    longest = run = 0
    for fall in falls:
        run = run + 1 if fall < 0 else 0
        longest = max(longest, run)
    full = [r for _, r, count in yearly(months, values) if count == 12]
    growth = values[-1] / config.INITIAL_VALUE
    mdd = min(falls)
    return {
        "cagr": cagr(values),
        "real_cagr": ((growth / (cpi[months[-1]] / cpi[months[0]])) ** (1 / years) - 1) * 100,
        "total_return": (growth - 1) * 100,
        "final_value": values[-1],
        "volatility": statistics.stdev(returns) * math.sqrt(12) * 100,
        "sharpe": statistics.mean(excess) / deviation * math.sqrt(12) if deviation else None,
        "sortino": statistics.mean(excess) / downside * math.sqrt(12) if downside else None,
        "mdd": mdd,
        "calmar": cagr(values) / abs(mdd) if mdd else None,
        "dd_months": longest,
        "best_year": max(full) if full else None,
        "worst_year": min(full) if full else None,
        "rebalances": len(events) - 1,
        "turnover": sum(e[1] for e in events if not e[3]) / years,
        "total_cost": sum(e[2] for e in events),
    }


def load(con):
    prices = {}
    for code, month, value in con.execute("SELECT code, month, adj_close FROM price_monthly"):
        prices.setdefault(code, {})[month] = value
    macro = {}
    for series, month, value in con.execute("SELECT series, month, value FROM macro_monthly"):
        macro.setdefault(series, {})[month] = value
    return prices, macro


def timeline(prices, macro):
    """The months in which every ETF has a price, every strategy can be computed, and the filled macro series."""
    first = max(min(series) for series in prices.values())
    last = min(max(series) for series in prices.values())
    months, month = [], first
    while month <= last:
        gaps = [code for code, series in prices.items() if month not in series]
        if gaps:
            raise RuntimeError(f"{month} 가격이 비어 있습니다: {', '.join(gaps)}")
        months.append(month)
        month = add_months(month, 1)
    filled_macro = {name: filled(series, min(series), last) for name, series in macro.items()}
    regimes = {m: found for m in months if (found := classify(filled_macro["INDPRO"], filled_macro["CPIAUCSL"], m))}
    start = next(i for i, m in enumerate(months) if i >= config.VOL_WINDOW and m in regimes)
    return months, start, regimes, filled_macro


def run(path=None):
    path = path or config.DB_PATH
    if not path.exists():
        raise SystemExit(f"{path} 가 없습니다. 먼저 make fetch 를 실행하세요.")
    con = schema.connect(path)
    prices, macro = load(con)
    months, start, regimes, macro = timeline(prices, macro)
    cpi, rates = macro["CPIAUCSL"], macro["FEDFUNDS"]
    offsets = range(min(config.OFFSETS, len(months) - start - 24))

    with con:
        schema.describe(con)
        schema.create(con, schema.RESULT_TABLES)
        schema.insert(con, "limitation", enumerate(config.LIMITATIONS, 1))
        schema.insert(con, "regime", [(key, *info) for key, info in config.REGIMES.items()])
        schema.insert(con, "regime_monthly", [(m, *regimes[m]) for m in months if m in regimes])
        schema.insert(con, "strategy", [(key, *info[:4], n) for n, (key, info) in enumerate(config.STRATEGIES.items())])
        schema.insert(con, "strategy_weight", [(key, regime, code, w) for key, info in config.STRATEGIES.items() if info[1] != "invvol"
                                               for regime, weights in info[4].items() for code, w in weights.items()])
        schema.insert(con, "frequency", [(key, *info, n) for n, (key, info) in enumerate(config.FREQUENCIES.items())])
        schema.insert(con, "metric", [(key, *info, n) for n, (key, info) in enumerate(config.METRICS.items())])
        last = len(months) - 1
        for strategy in config.STRATEGIES:
            schema.insert(con, "current_target", [(strategy, months[last], regimes[months[last]][-1], code, w)
                                                  for code, w in target(strategy, prices, months, last, regimes).items()])
            hold = {o: cagr(simulate(prices, months, regimes, strategy, 0, start + o)[0]) for o in offsets}
            for frequency, (_, every, _) in config.FREQUENCIES.items():
                key = (strategy, frequency)
                values, events, final = simulate(prices, months, regimes, strategy, every, start)
                period = months[start:]
                result = metrics(period, values, events, cpi, rates)
                tried = []
                for offset in offsets:
                    other = simulate(prices, months, regimes, strategy, every, start + offset)[0]
                    tried.append((months[start + offset], cagr(other), min(drawdowns(other))))
                result.update({
                    "sens_cagr_median": statistics.median(t[1] for t in tried),
                    "sens_cagr_min": min(t[1] for t in tried),
                    "sens_cagr_max": max(t[1] for t in tried),
                    "sens_mdd_median": statistics.median(t[2] for t in tried),
                    "sens_beats_hold": None if not every else 100 * sum(t[1] > hold[o] + 1e-9 for o, t in zip(offsets, tried)) / len(tried),
                })
                schema.insert(con, "metric_value", [(*key, name, value) for name, value in result.items()])
                schema.insert(con, "equity", [(*key, m, v, d) for m, v, d in zip(period, values, drawdowns(values))])
                schema.insert(con, "yearly_return", [(*key, *row) for row in yearly(period, values)])
                schema.insert(con, "rebalance", [(*key, m, regimes[m][-1], turnover, cost, initial) for m, turnover, cost, initial, _ in events])
                schema.insert(con, "rebalance_weight", [(*key, e[0], code, a, b) for e in events for code, (a, b) in e[4].items()])
                schema.insert(con, "final_weight", [(*key, code, w) for code, w in final.items()])
                schema.insert(con, "start_sensitivity", [(*key, *row) for row in tried])
        for meta in (
            ("backtest_at", dt.datetime.now().astimezone().isoformat(timespec="seconds"), "백테스트를 실행한 시각"),
            ("start_month", months[start], "백테스트 최초 매수 월말"),
            ("end_month", months[-1], "백테스트 마지막 월말"),
            ("initial_value", config.INITIAL_VALUE, "초기 투자금 (USD)"),
            ("cost_rate_pct", config.COST_RATE * 100, "거래금액 대비 거래비용 (%)"),
            ("publication_lag_months", config.PUBLICATION_LAG, "거시지표 발표 지연으로 가정한 개월 수"),
            ("momentum_months", config.MOMENTUM_MONTHS, "국면 판정: 전년 대비 증가율을 몇 개월 전과 비교하는지"),
            ("vol_window_months", config.VOL_WINDOW, "역변동성 비중에 쓰는 수익률 개월 수"),
            ("sensitivity_starts", len(offsets), "시작월 민감도에서 시험한 시작월 수"),
            ("benchmark", config.BENCHMARK, "그래프의 비교 기준 전략 ID"),
        ):
            schema.set_meta(con, *meta)
    con.close()
    print(f"백테스트 완료: {months[start]} ~ {months[-1]}, 전략 {len(config.STRATEGIES)} x 주기 {len(config.FREQUENCIES)} -> {path}")
