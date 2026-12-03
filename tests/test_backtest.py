import datetime as dt
import sqlite3
import tempfile
import unittest
from pathlib import Path

from macro_etf_rebalance import backtest, config, fetch, report, schema


class Result:
    stale = False

    def __init__(self, rows):
        self.rows = rows


class FakeHub:
    """Ten years of made-up months: every ETF grows at its own steady, slightly wavy pace."""

    def series(self, source, key):
        rows, month = [], "2005-01"
        for i in range(168):
            if source == "yahoo_monthly":
                value = 100 * (1 + .002 * (1 + list(config.ASSETS).index(key) % 4)) ** i * (1 + .02 * ((i * 7 + len(key)) % 5 - 2) / 2)
                rows.append({"date": month + "-01", "close": value, "adj_close": value})
            else:
                value = 100 + i * .2 + ((i // 9 if key == "INDPRO" else i // 14) % 2) * 3
                rows.append({"date": month + "-01", "value": value})
            month = backtest.add_months(month, 1)
        return Result(rows)


class BacktestTest(unittest.TestCase):
    def test_month_arithmetic(self):
        self.assertEqual(backtest.add_months("2020-01", -2), "2019-11")
        self.assertEqual(backtest.add_months("2020-12", 1), "2021-01")

    def test_unfinished_month_and_snapshots_are_dropped(self):
        rows = [{"date": d, "adj_close": 1.0, "close": 1.0} for d in ("2026-11-01", "2026-12-01", "2026-12-02")]
        self.assertEqual(list(fetch.monthly_prices(rows, dt.date(2026, 12, 3))), ["2026-11"])
        self.assertEqual(list(fetch.monthly_prices(rows, dt.date(2027, 1, 3))), ["2026-11", "2026-12"])

    def test_regime_ignores_figures_not_yet_published(self):
        series = {backtest.add_months("2018-01", i): 100.0 + i for i in range(48)}
        seen = backtest.classify(series, series, "2020-06")
        later = {m: (v if m <= "2020-04" else v * 10) for m, v in series.items()}
        self.assertEqual(backtest.classify(later, later, "2020-06"), seen)
        self.assertEqual(seen[0], "2020-04")

    def test_weights_sum_to_one(self):
        for key, info in config.STRATEGIES.items():
            for weights in info[4].values():
                self.assertAlmostEqual(sum(weights.values()), 1.0, msg=key)
                self.assertLessEqual(set(weights), set(config.ASSETS))

    def test_rebalancing_and_holding(self):
        months = [backtest.add_months("2020-01", i) for i in range(4)]
        prices = {"SPY": dict(zip(months, [100, 200, 200, 200])), "IEF": dict(zip(months, [100, 100, 100, 100]))}
        held, events, final = backtest.simulate(prices, months, {}, "classic6040", 0, 0)
        start = config.INITIAL_VALUE * (1 - config.COST_RATE)
        self.assertAlmostEqual(held[-1], start * 1.6)
        self.assertAlmostEqual(final["SPY"], .75)
        self.assertEqual(len(events), 1)
        values, events, final = backtest.simulate(prices, months, {}, "classic6040", 1, 0)
        self.assertEqual(len(events), 3)  # purchase and two rebalances; none in the last month
        self.assertAlmostEqual(events[1][1], 15.0)  # 75% -> 60%
        self.assertAlmostEqual(values[1], start * 1.6 * (1 - .3 * config.COST_RATE))

    def test_metrics(self):
        months = [backtest.add_months("2020-01", i) for i in range(13)]
        values = [config.INITIAL_VALUE] * 12 + [config.INITIAL_VALUE * 1.1]
        values[6] = config.INITIAL_VALUE * .8
        result = backtest.metrics(months, values, [(months[0], 50, 0, 1, {})], {m: 100.0 for m in months}, {})
        self.assertAlmostEqual(result["cagr"], 10.0)
        self.assertAlmostEqual(result["real_cagr"], 10.0)
        self.assertAlmostEqual(result["mdd"], -20.0)
        self.assertEqual(result["dd_months"], 1)

    def test_pipeline_describes_everything(self):
        with tempfile.TemporaryDirectory() as folder:
            db, out = Path(folder) / "t.db", Path(folder) / "reports"
            fetch.run(FakeHub(), db, dt.date(2026, 1, 1))
            backtest.run(db)
            backtest.run(db)  # a second run replaces the first
            report.run(db, out)
            con = sqlite3.connect(db)
            tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            self.assertEqual(tables, set(schema.TABLES))
            for table in tables:
                columns = [r[1] for r in con.execute(f"PRAGMA table_info({table})")]
                described = [r[0] for r in con.execute(
                    "SELECT column_name FROM column_description WHERE table_name=? AND description<>'' ORDER BY position", (table,))]
                self.assertEqual(described, columns, table)
            undescribed = con.execute("SELECT DISTINCT metric FROM metric_value WHERE metric NOT IN (SELECT metric FROM metric)").fetchall()
            self.assertEqual(undescribed, [])
            runs = con.execute("SELECT count(*) FROM (SELECT DISTINCT strategy, frequency FROM equity)").fetchone()[0]
            self.assertEqual(runs, len(config.STRATEGIES) * len(config.FREQUENCIES))
            con.close()
            self.assertTrue((out / "favicon.svg").is_file())
            for name in ("index.html", "db.html"):
                self.assertNotIn("/*DATA*/", (out / name).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
