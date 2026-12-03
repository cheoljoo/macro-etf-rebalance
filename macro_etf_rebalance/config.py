"""Assumptions, universe, strategies and the words that describe them. Everything here is copied into the database."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.environ.get("MACRO_ETF_DB") or ROOT / "data" / "macro_etf.db")
REPORT_DIR = ROOT / "reports"
RESEARCH_MD = ROOT / "macro-etf-asset-allocation-oss.md"
HUB_DIR = Path(os.environ.get("MARKET_DATA_HUB_DIR") or Path.home() / "market-data-hub")
PROJECT = "macro-etf-rebalance"
PROJECT_DESCRIPTION = "매크로 상태를 보고 ETF 자산배분을 정하고 리밸런싱 주기별로 백테스트"

INITIAL_VALUE = 10000.0
COST_RATE = 0.001  # 10 bp of the traded amount
PUBLICATION_LAG = 2  # months between a macro figure's month and the month-end that may use it
MOMENTUM_MONTHS = 6  # growth / inflation direction: year-on-year now against this many months earlier
VOL_WINDOW = 12  # months of returns for inverse-volatility weights
OFFSETS = 60  # start months tried in the start-date sensitivity test
BENCHMARK = "spy"

# code: (name, asset class, description)
ASSETS = {
    "SPY": ("SPDR S&P 500 ETF", "미국 주식", "미국 대형주 500개. 성장 국면의 핵심 위험자산"),
    "EFA": ("iShares MSCI EAFE ETF", "선진국 주식", "미국·캐나다를 뺀 선진국 주식"),
    "EEM": ("iShares MSCI Emerging Markets ETF", "신흥국 주식", "신흥국 주식. 성장과 물가가 함께 오를 때의 위험자산"),
    "VNQ": ("Vanguard Real Estate ETF", "부동산(리츠)", "미국 상장 리츠"),
    "TLT": ("iShares 20+ Year Treasury Bond ETF", "미국 장기국채", "잔존만기 20년 이상 국채. 경기 둔화·금리 하락에 강함"),
    "IEF": ("iShares 7-10 Year Treasury Bond ETF", "미국 중기국채", "잔존만기 7~10년 국채"),
    "SHY": ("iShares 1-3 Year Treasury Bond ETF", "미국 단기국채", "잔존만기 1~3년 국채. 현금 대용"),
    "TIP": ("iShares TIPS Bond ETF", "물가연동국채", "원금이 소비자물가에 연동되는 국채"),
    "LQD": ("iShares iBoxx Investment Grade Corporate Bond ETF", "투자등급 회사채", "미국 투자등급 회사채"),
    "GLD": ("SPDR Gold Shares", "금", "금 현물. 실질금리 하락·불확실성 대비"),
    "DBC": ("Invesco DB Commodity Index Tracking Fund", "원자재", "에너지·금속·농산물 선물 바스켓. 물가 상승에 강함"),
}

# FRED id: (name, unit, description)
MACRO = {
    "INDPRO": ("산업생산지수", "지수(2017=100)", "미국 광공업 생산. 이 프로젝트의 '성장' 지표"),
    "CPIAUCSL": ("소비자물가지수(계절조정)", "지수(1982-84=100)", "미국 도시 소비자물가. 이 프로젝트의 '물가' 지표이자 실질수익률 계산의 기준"),
    "FEDFUNDS": ("연방기금금리(월평균)", "연 %", "샤프·소르티노 비율의 무위험수익률로 사용"),
}

# id: (name, growth direction, inflation direction, description)
REGIMES = {
    "goldilocks": ("골디락스", "up", "down", "성장 가속 + 물가 둔화. 주식·리츠·회사채에 우호적"),
    "reflation": ("리플레이션", "up", "up", "성장 가속 + 물가 가속. 주식·원자재·물가연동채"),
    "stagflation": ("스태그플레이션", "down", "up", "성장 둔화 + 물가 가속. 금·원자재·물가연동채·단기채"),
    "deflation": ("디플레이션/둔화", "down", "down", "성장 둔화 + 물가 둔화. 장기·중기 국채 중심"),
}

# id: (name, kind, description, referenced projects, {regime or "": {code: weight}})
STRATEGIES = {
    "macro": ("매크로 국면", "regime", "성장(산업생산)과 물가(CPI)의 방향으로 4국면을 나누고, 리밸런싱 시점의 국면에 맞는 비중을 선택한다",
              "oj0nathan/Macro_Regime_Switching_Model, TTB10/bordeaux-multi-asset-lab, GavinHuang0/global-macro-regime-allocation 의 '국면 → ETF 비중' 구조 (코드는 가져오지 않음, 비중은 이 프로젝트가 정함)", {
                  "goldilocks": {"SPY": .50, "EFA": .10, "VNQ": .10, "IEF": .20, "LQD": .10},
                  "reflation": {"SPY": .30, "EEM": .15, "DBC": .20, "TIP": .15, "VNQ": .10, "GLD": .10},
                  "stagflation": {"GLD": .30, "DBC": .20, "TIP": .30, "SHY": .20},
                  "deflation": {"TLT": .40, "IEF": .20, "SHY": .10, "GLD": .10, "SPY": .20}}),
    "classic6040": ("60/40", "static", "미국 주식 60% + 미국 중기국채 40%. 가장 널리 쓰는 기준 배분", "일반적인 기준 포트폴리오",
                    {"": {"SPY": .60, "IEF": .40}}),
    "allweather": ("올웨더", "static", "Ray Dalio 방식으로 널리 알려진 개인용 비중. 어느 경제 환경에서도 버티는 것이 목표", "jfan1256/awf-ray-dalio, IanLKaplan/all_weather_portfolio",
                   {"": {"SPY": .30, "TLT": .40, "IEF": .15, "GLD": .075, "DBC": .075}}),
    "permanent": ("영구 포트폴리오", "static", "Harry Browne 의 주식·장기채·금·단기채 25%씩", "penny-vault/permanent-portfolio",
                  {"": {"SPY": .25, "TLT": .25, "GLD": .25, "SHY": .25}}),
    "global": ("글로벌 분산", "static", "주식(미국·선진·신흥) 55%, 채권 30%, 금·리츠 15%의 고정 분산 배분", "Bogleheads 식 lazy portfolio (sarvjeets/lakshmi, dashed/rebalance-app 참고)",
               {"": {"SPY": .30, "EFA": .15, "EEM": .10, "IEF": .20, "TIP": .10, "GLD": .10, "VNQ": .05}}),
    "invvol": ("역변동성", "invvol", f"SPY·TLT·IEF·GLD·DBC 를 최근 {VOL_WINDOW}개월 변동성의 역수에 비례해 배분 (상관관계를 무시한 간이 리스크 패리티)",
               "convexfi/riskparity.py, hxlog/balanced-portfolio 의 리스크 패리티를 단순화", {"": {c: .2 for c in ("SPY", "TLT", "IEF", "GLD", "DBC")}}),
    "spy": ("S&P 500 (기준)", "static", "SPY 100%. 비교 기준선", "-", {"": {"SPY": 1.0}}),
}

# id: (name, months between rebalances or 0 for never, description)
FREQUENCIES = {
    "m6": ("6개월", 6, "6개월마다 목표 비중을 다시 계산해 맞춘다"),
    "y1": ("1년", 12, "1년마다 목표 비중을 다시 계산해 맞춘다"),
    "y5": ("5년", 60, "5년마다 목표 비중을 다시 계산해 맞춘다"),
    "y10": ("10년", 120, "10년마다 목표 비중을 다시 계산해 맞춘다"),
    "hold": ("고수", 0, "시작할 때 정한 배분으로 사고 다시 손대지 않는다 (비중은 가격에 따라 변함)"),
}

# id: (name, unit, higher is better (1/0/None), description, formula)
METRICS = {
    "cagr": ("연복리수익률(CAGR)", "%", 1, "해마다 같은 비율로 불었다고 할 때의 연간 수익률. 장기 성과의 대표값", "(최종금액 / 초기금액)^(12 / 개월수) - 1"),
    "real_cagr": ("실질 CAGR", "%", 1, "미국 소비자물가 상승분을 뺀 연복리수익률. 구매력이 실제로 늘어난 속도", "((최종/초기) / (CPI끝/CPI시작))^(12/개월수) - 1"),
    "total_return": ("총수익률", "%", 1, "전 기간 누적 수익률", "최종금액 / 초기금액 - 1"),
    "final_value": ("최종금액", "USD", 1, f"{INITIAL_VALUE:,.0f} USD 로 시작했을 때 마지막 달의 금액", "마지막 달의 평가금액"),
    "volatility": ("연변동성", "%", 0, "월수익률이 흔들리는 정도를 연 단위로 환산. 낮을수록 안정적", "월수익률 표준편차 x √12"),
    "sharpe": ("샤프 비율", "", 1, "변동성 1단위당 무위험수익률 초과 수익. 높을수록 위험 대비 성과가 좋음", "평균(월수익률 - 무위험) / 표준편차(월수익률 - 무위험) x √12"),
    "sortino": ("소르티노 비율", "", 1, "샤프와 같지만 손실 방향의 흔들림만 위험으로 본다", "평균(초과수익) / √평균(min(초과수익,0)²) x √12"),
    "mdd": ("최대낙폭(MDD)", "%", 1, "고점 대비 가장 크게 빠진 비율(음수). 0에 가까울수록 좋음. 월말 값 기준이라 일중·월중 낙폭보다 작게 나옴", "min(평가금액 / 직전 최고금액 - 1)"),
    "calmar": ("칼마 비율", "", 1, "최대낙폭 1단위당 연수익률", "CAGR / |MDD|"),
    "dd_months": ("최장 회복기간", "개월", 0, "직전 고점을 다시 넘지 못한 가장 긴 기간(진행 중인 기간 포함)", "연속으로 고점 아래에 있던 개월 수의 최댓값"),
    "best_year": ("최고 연수익률", "%", 1, "달력 연도별 수익률 중 가장 높은 값 (12개월이 다 있는 해만)", "max(연간 수익률)"),
    "worst_year": ("최악 연수익률", "%", 1, "달력 연도별 수익률 중 가장 낮은 값 (12개월이 다 있는 해만)", "min(연간 수익률)"),
    "rebalances": ("리밸런싱 횟수", "회", None, "최초 매수를 뺀 리밸런싱 실행 횟수", "개수"),
    "turnover": ("연평균 회전율", "%", 0, "리밸런싱으로 사고판 비중(편도)의 연평균. 높을수록 비용·세금 부담이 큼", "Σ(Σ|목표-현재| / 2) / 연수 (최초 매수 제외)"),
    "total_cost": ("누적 거래비용", "USD", 0, f"최초 매수와 리밸런싱의 거래비용 합계 (거래금액의 {COST_RATE:.2%})", "Σ(거래금액 x 비용률)"),
    "sens_cagr_median": ("시작월별 CAGR 중앙값", "%", 1, f"시작월을 {OFFSETS}가지로 바꿔 끝까지 돌렸을 때 CAGR의 중앙값. 특정 시작일의 운을 덜어낸 값", "median(CAGR)"),
    "sens_cagr_min": ("시작월별 CAGR 최저", "%", 1, "가장 운이 나쁜 시작월의 CAGR", "min(CAGR)"),
    "sens_cagr_max": ("시작월별 CAGR 최고", "%", 1, "가장 운이 좋은 시작월의 CAGR", "max(CAGR)"),
    "sens_mdd_median": ("시작월별 MDD 중앙값", "%", 1, "시작월별 최대낙폭의 중앙값", "median(MDD)"),
    "sens_beats_hold": ("고수 대비 우위 비율", "%", 1, "같은 시작월에서 '고수'보다 CAGR이 높았던 경우의 비율", "count(CAGR > 고수의 CAGR) / 시작월 수"),
}

LIMITATIONS = [
    "거시지표는 FRED의 현재 수정치다. 당시 처음 발표된 값(vintage)이 아니므로 매크로 전략의 성과는 실제보다 좋게 나올 수 있다.",
    "국면별 비중과 규칙은 과거를 알고 있는 상태에서 정한 것이다(표본 내 설계). 미래 성과를 보장하지 않는다.",
    "백테스트 기간이 약 20년이라 5년·10년 주기는 리밸런싱이 몇 번 없다. 주기 간 차이는 통계적으로 약한 근거다.",
    "시작월 민감도의 시작월들은 기간이 크게 겹쳐 서로 독립인 표본이 아니다.",
    "월말 가격 기준이며 세금, 환율(원화 환산), 매수·매도 호가차, 최소 거래단위는 반영하지 않았다. 금액은 모두 USD.",
    "수정종가(배당 재투자 가정)는 Yahoo의 비공식 API 값이다.",
    "투자 권유가 아니라 규칙 비교를 위한 연구 자료다.",
]
