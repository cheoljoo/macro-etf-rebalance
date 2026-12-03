"""Copy the ETF prices and macro figures from market-data-hub into the project database."""

import datetime as dt
import re
import sys

from . import config, schema


def monthly_prices(rows, today):
    """{month: (close, adj_close)} of finished months. Month bars are dated the 1st; other dates are snapshots taken mid-month."""
    current = today.strftime("%Y-%m")
    return {r["date"][:7]: (r.get("close"), r["adj_close"]) for r in rows
            if r["date"].endswith("-01") and r["date"][:7] < current and r.get("adj_close")}


def parse_research(text):
    """The project tables of the research note: category, name, url, stars, license, last push, description."""
    found, category = [], ""
    for line in text.splitlines():
        if line.startswith("### "):
            category = line[4:].strip()
            continue
        match = re.match(r"\| \[(.+?)\]\((.+?)\) \| ([\d,]+) \| (.+?) \| (.+?) \| (.+?) \|\s*$", line)
        if match and category:
            name, url, stars, license_, pushed, words = match.groups()
            found.append((category, name, url, int(stars.replace(",", "")), license_, pushed, words.replace("&amp;", "&")))
    return found


def open_hub():
    if not (config.HUB_DIR / "market_data_hub").is_dir():
        sys.exit(f"market-data-hub 를 찾을 수 없습니다: {config.HUB_DIR} (MARKET_DATA_HUB_DIR 로 위치 지정)")
    sys.path.insert(0, str(config.HUB_DIR))
    from market_data_hub import Hub

    return Hub(config.PROJECT, description=config.PROJECT_DESCRIPTION)


def run(hub=None, path=None, today=None):
    hub = hub or open_hub()
    today = today or dt.date.today()
    stale, prices, macro = [], [], []

    def series(source, key):
        result = hub.series(source, key)
        if result.stale:
            stale.append(f"{source}:{key}")
        return result.rows

    for code in config.ASSETS:
        found = monthly_prices(series("yahoo_monthly", code), today)
        if not found:
            raise RuntimeError(f"{code}: 월별 가격이 없습니다")
        prices += [(code, month, close, adjusted) for month, (close, adjusted) in sorted(found.items())]
        print(f"  {code}: {min(found)} ~ {max(found)} ({len(found)}개월)")
    for name in config.MACRO:
        rows = series("fred", name)
        macro += [(name, r["date"][:7], r["value"]) for r in rows]
        print(f"  {name}: {rows[0]['date'][:7]} ~ {rows[-1]['date'][:7]}")
    research = parse_research(config.RESEARCH_MD.read_text(encoding="utf-8")) if config.RESEARCH_MD.exists() else []

    con = schema.connect(path or config.DB_PATH)
    with con:
        schema.describe(con)
        schema.create(con, schema.SOURCE_TABLES)
        schema.insert(con, "asset", [(code, *info) for code, info in config.ASSETS.items()])
        schema.insert(con, "macro_series", [(code, *info) for code, info in config.MACRO.items()])
        schema.insert(con, "price_monthly", prices)
        schema.insert(con, "macro_monthly", macro)
        schema.insert(con, "oss_project", {row[2]: row for row in research}.values())
        schema.set_meta(con, "fetched_at", dt.datetime.now().astimezone().isoformat(timespec="seconds"), "가격·지표를 market-data-hub 에서 가져온 시각")
        schema.set_meta(con, "stale_series", ", ".join(stale) or "없음", "새로 받기에 실패해 이전 값을 쓴 항목")
    con.close()
    if stale:
        print("경고: 새로 받지 못해 이전 값을 사용:", ", ".join(stale), file=sys.stderr)
    print(f"저장: {path or config.DB_PATH} (가격 {len(prices)}행, 지표 {len(macro)}행, 조사 프로젝트 {len(research)}개)")
