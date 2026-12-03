"""Database tables. Every table and column is declared together with its description, and both are stored in the database."""

import sqlite3

from . import config

# table: (description, primary key, [(column, type, unit, description)])
TABLES = {
    "table_description": ("이 DB의 표 설명", "table_name", [
        ("table_name", "TEXT", "", "표 이름"), ("description", "TEXT", "", "표에 담긴 내용"), ("position", "INTEGER", "", "화면에 보여주는 순서")]),
    "column_description": ("이 DB의 열(수치) 설명", "table_name, column_name", [
        ("table_name", "TEXT", "", "표 이름"), ("column_name", "TEXT", "", "열 이름"), ("unit", "TEXT", "", "단위"),
        ("description", "TEXT", "", "값의 뜻"), ("position", "INTEGER", "", "열 순서")]),
    "meta": ("실행 조건과 가정, 만든 시각", "key", [
        ("key", "TEXT", "", "항목 이름"), ("value", "TEXT", "", "값"), ("description", "TEXT", "", "항목의 뜻")]),
    "limitation": ("결과를 읽을 때 알아야 할 한계", "number", [
        ("number", "INTEGER", "", "번호"), ("description", "TEXT", "", "한계 내용")]),
    "asset": ("투자 대상 ETF", "code", [
        ("code", "TEXT", "", "미국 상장 티커"), ("name", "TEXT", "", "ETF 이름"), ("asset_class", "TEXT", "", "자산군"), ("description", "TEXT", "", "역할 설명")]),
    "price_monthly": ("ETF 월말 가격 (market-data-hub 의 yahoo_monthly)", "code, month", [
        ("code", "TEXT", "", "ETF 티커"), ("month", "TEXT", "YYYY-MM", "달"), ("close", "REAL", "USD", "월말 종가(분할 반영, 배당 미반영)"),
        ("adj_close", "REAL", "USD", "월말 수정종가(배당 재투자 반영). 백테스트 수익률은 이 값으로 계산")]),
    "macro_series": ("거시지표 항목 설명", "series", [
        ("series", "TEXT", "", "FRED 시리즈 ID"), ("name", "TEXT", "", "지표 이름"), ("unit", "TEXT", "", "단위"), ("description", "TEXT", "", "지표의 뜻과 쓰임")]),
    "macro_monthly": ("거시지표 월별 값 (FRED, 현재 수정치)", "series, month", [
        ("series", "TEXT", "", "FRED 시리즈 ID"), ("month", "TEXT", "YYYY-MM", "지표의 기준월"), ("value", "REAL", "macro_series.unit", "지표 값")]),
    "regime": ("매크로 국면 정의", "regime", [
        ("regime", "TEXT", "", "국면 ID"), ("name", "TEXT", "", "국면 이름"), ("growth_direction", "TEXT", "up/down", "성장 방향"),
        ("inflation_direction", "TEXT", "up/down", "물가 방향"), ("description", "TEXT", "", "설명")]),
    "regime_monthly": ("월말마다 판정한 매크로 국면", "month", [
        ("month", "TEXT", "YYYY-MM", "판정하는 월말"), ("data_month", "TEXT", "YYYY-MM", "판정에 쓴 지표의 기준월 (발표 지연 반영)"),
        ("indpro_yoy", "REAL", "%", "산업생산지수의 전년 동월 대비 증가율"), ("indpro_yoy_before", "REAL", "%", f"{config.MOMENTUM_MONTHS}개월 전의 산업생산 전년 대비 증가율"),
        ("cpi_yoy", "REAL", "%", "소비자물가의 전년 동월 대비 상승률"), ("cpi_yoy_before", "REAL", "%", f"{config.MOMENTUM_MONTHS}개월 전의 소비자물가 전년 대비 상승률"),
        ("regime", "TEXT", "", "판정한 국면 ID")]),
    "strategy": ("비교하는 자산배분 전략", "strategy", [
        ("strategy", "TEXT", "", "전략 ID"), ("name", "TEXT", "", "전략 이름"), ("kind", "TEXT", "", "static=고정 비중, regime=국면별 비중, invvol=변동성 역비례"),
        ("description", "TEXT", "", "전략 규칙"), ("reference", "TEXT", "", "아이디어를 참고한 공개 프로젝트"), ("position", "INTEGER", "", "표시 순서(색상 고정)")]),
    "strategy_weight": ("전략의 목표 비중 (역변동성은 매번 계산하므로 rebalance_weight 참조)", "strategy, regime, code", [
        ("strategy", "TEXT", "", "전략 ID"), ("regime", "TEXT", "", "국면 ID (고정 비중 전략은 빈 값)"), ("code", "TEXT", "", "ETF 티커"), ("weight", "REAL", "비율(0~1)", "목표 비중")]),
    "current_target": ("가장 최근 월말 자료로 계산한 전략별 목표 비중", "strategy, code", [
        ("strategy", "TEXT", "", "전략 ID"), ("month", "TEXT", "YYYY-MM", "기준 월말"), ("regime", "TEXT", "", "그 달의 매크로 국면"),
        ("code", "TEXT", "", "ETF 티커"), ("weight", "REAL", "비율(0~1)", "목표 비중")]),
    "frequency": ("리밸런싱 주기", "frequency", [
        ("frequency", "TEXT", "", "주기 ID"), ("name", "TEXT", "", "주기 이름"), ("months", "INTEGER", "개월", "리밸런싱 간격 (0=하지 않음)"),
        ("description", "TEXT", "", "설명"), ("position", "INTEGER", "", "표시 순서(색상 고정)")]),
    "metric": ("성과 지표 설명", "metric", [
        ("metric", "TEXT", "", "지표 ID"), ("name", "TEXT", "", "지표 이름"), ("unit", "TEXT", "", "단위"),
        ("higher_is_better", "INTEGER", "1/0", "1=클수록 좋음, 0=작을수록 좋음, 빈 값=우열 없음"), ("description", "TEXT", "", "지표의 뜻"),
        ("formula", "TEXT", "", "계산식"), ("position", "INTEGER", "", "표시 순서")]),
    "metric_value": ("전략 x 주기별 성과 지표 값", "strategy, frequency, metric", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("metric", "TEXT", "", "지표 ID (뜻은 metric 표)"),
        ("value", "REAL", "metric.unit", "지표 값 (% 단위 지표는 12.3 = 12.3%)")]),
    "equity": ("전략 x 주기별 월말 평가금액", "strategy, frequency, month", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("month", "TEXT", "YYYY-MM", "월말"),
        ("value", "REAL", "USD", f"평가금액 (시작 {config.INITIAL_VALUE:,.0f} USD, 거래비용 차감)"), ("drawdown", "REAL", "%", "그때까지의 최고금액 대비 하락률")]),
    "yearly_return": ("전략 x 주기별 달력 연도 수익률", "strategy, frequency, year", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("year", "INTEGER", "년", "연도"),
        ("return_pct", "REAL", "%", "그 해의 수익률"), ("months", "INTEGER", "개월", "그 해에 포함된 개월 수 (12 미만이면 일부 기간)")]),
    "rebalance": ("매수·리밸런싱 실행 기록", "strategy, frequency, month", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("month", "TEXT", "YYYY-MM", "실행한 월말"),
        ("regime", "TEXT", "", "그때의 매크로 국면"), ("turnover", "REAL", "%", "바꾼 비중(편도). 최초 매수는 50% 로 계산되며 회전율 지표에서는 제외"),
        ("cost", "REAL", "USD", "거래비용"), ("initial", "INTEGER", "1/0", "1=최초 매수")]),
    "rebalance_weight": ("리밸런싱 때의 비중 변화", "strategy, frequency, month, code", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("month", "TEXT", "YYYY-MM", "실행한 월말"), ("code", "TEXT", "", "ETF 티커"),
        ("weight_before", "REAL", "비율(0~1)", "리밸런싱 직전 비중"), ("weight_after", "REAL", "비율(0~1)", "리밸런싱 직후 목표 비중")]),
    "final_weight": ("마지막 월말의 실제 보유 비중 (고수 전략이 얼마나 벌어졌는지)", "strategy, frequency, code", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("code", "TEXT", "", "ETF 티커"), ("weight", "REAL", "비율(0~1)", "마지막 월말 비중")]),
    "start_sensitivity": ("시작월을 바꿔 가며 돌린 결과", "strategy, frequency, start_month", [
        ("strategy", "TEXT", "", "전략 ID"), ("frequency", "TEXT", "", "주기 ID"), ("start_month", "TEXT", "YYYY-MM", "최초 매수 월말"),
        ("cagr", "REAL", "%", "그 시작월부터 마지막 달까지의 CAGR"), ("mdd", "REAL", "%", "같은 기간 최대낙폭")]),
    "oss_project": ("조사한 공개 자산배분 프로젝트 (macro-etf-asset-allocation-oss.md)", "url", [
        ("category", "TEXT", "", "분류"), ("name", "TEXT", "", "저장소"), ("url", "TEXT", "", "주소"), ("stars", "INTEGER", "개", "조사 시점의 별 수"),
        ("license", "TEXT", "", "라이선스"), ("last_push", "TEXT", "YYYY-MM", "마지막 push/활동"), ("description", "TEXT", "", "내용")]),
}

# tables written by each step; rebuilt as a whole so the database never mixes two runs
SOURCE_TABLES = ("asset", "price_monthly", "macro_series", "macro_monthly", "oss_project")
RESULT_TABLES = ("limitation", "regime", "regime_monthly", "strategy", "strategy_weight", "current_target", "frequency", "metric",
                 "metric_value", "equity", "yearly_return", "rebalance", "rebalance_weight", "final_weight", "start_sensitivity")


def connect(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(path)


def create(con, names):
    for name in names:
        _, key, columns = TABLES[name]
        con.execute(f"DROP TABLE IF EXISTS {name}")
        con.execute(f"CREATE TABLE {name}({', '.join(f'{c[0]} {c[1]}' for c in columns)}, PRIMARY KEY({key}))")


def describe(con):
    """(Re)write the descriptions of all tables and columns."""
    create(con, ("table_description", "column_description"))
    for position, (name, (text, _, columns)) in enumerate(TABLES.items()):
        con.execute("INSERT INTO table_description VALUES(?,?,?)", (name, text, position))
        con.executemany("INSERT INTO column_description VALUES(?,?,?,?,?)",
                        [(name, column, unit, words, number) for number, (column, _, unit, words) in enumerate(columns)])
    con.execute("CREATE TABLE IF NOT EXISTS meta(key TEXT, value TEXT, description TEXT, PRIMARY KEY(key))")


def insert(con, table, rows):
    rows = list(rows)
    if rows:
        con.executemany(f"INSERT INTO {table} VALUES({','.join('?' * len(TABLES[table][2]))})", rows)


def set_meta(con, key, value, description):
    con.execute("INSERT OR REPLACE INTO meta VALUES(?,?,?)", (key, str(value), description))
