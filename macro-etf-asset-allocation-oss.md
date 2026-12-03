---
title: 매크로 관점 ETF 자산배분 오픈소스 프로젝트 (GitHub·GitLab)
type: strategy
tags: [asset-allocation, etf, macro, open-source]
updated: 2026-12-03
sources: [raw/data/20261203-oss-asset-allocation-search.tsv]
---

# 매크로 관점 ETF 자산배분 오픈소스 프로젝트

## 요약
2026-12-03 기준 GitHub·GitLab 검색 결과에서 고른 112개. 매크로 국면 기반 ETF 배분에 직접 해당하는 저장소(A)는 대부분 별이 적은 개인 연구이고, 성숙한 것은 범용 도구(G~I)다. GitLab은 해당 주제가 드물다.

## 상세
- ★·라이선스·날짜는 GitHub/GitLab API 값(2026-12-03). 설명은 저장소 설명과 README 앞부분 기준이며, 일부는 이름·설명만 확인.
- 코드는 실행하지 않았고 각 저장소의 백테스트 성과는 **미확인**.
- "없음 ⚠"은 라이선스가 감지되지 않은 저장소다. 소스는 공개돼 있어도 엄밀히는 오픈소스가 아니므로 재사용 전에 저작자 허락이 필요하다.
- GitLab 검색은 이름·설명 중심의 공개 API(비로그인)라 누락이 있을 수 있다.

### A. 매크로 국면(성장·물가·유동성) → ETF 배분
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [GavinHuang0/global-macro-regime-allocation](https://github.com/GavinHuang0/global-macro-regime-allocation) | 2 | 없음 ⚠ | 2026-12 | 미국 성장·물가 국면을 당시 발표치(vintage)로 베이지안 추정해 자산군 ETF 비중으로 변환, 주간 스냅샷 |
| [TTB10/bordeaux-multi-asset-lab](https://github.com/TTB10/bordeaux-multi-asset-lab) | 2 | MIT | 2026-08 | UCITS ETF 49개, FRED 지표 6개, 매크로 국면 5개 기반 전술 배분. 대시보드·백서(프랑스어) |
| [xdeng26-cloud/macroai-regime-engine](https://github.com/xdeng26-cloud/macroai-regime-engine) | 38 | 없음 ⚠ | 2026-06 | FRED + K-means 국면 분류 + Random Forest로 SPY/QQQ/TLT 20일 신호, Streamlit |
| [oj0nathan/Macro_Regime_Switching_Model](https://github.com/oj0nathan/Macro_Regime_Switching_Model) | 1 | 없음 ⚠ | 2025-12 | 성장·물가 HMM, SPY/TLT/HYG/DBC/GLD 국면별 백테스트 |
| [james-anders0n/Macroeconomic-Regime-Classification-and-Allocation-Model](https://github.com/james-anders0n/Macroeconomic-Regime-Classification-and-Allocation-Model) | 1 | 없음 ⚠ | 2026-09 | 성장·물가·금융여건 합성지표, 4국면 HMM(골디락스/리플레이션/스태그/디플레) |
| [Venya04/Economic-Regime-Asset-Allocation-With-Fred](https://github.com/Venya04/Economic-Regime-Asset-Allocation-With-Fred) | 1 | 없음 ⚠ | 2025-10 | FRED로 4국면(과열/회복/스태그/수축) 분류 후 비중 조정 |
| [Snow-Ouyang/Regime-Aware-All-Weather-Portfolio](https://github.com/Snow-Ouyang/Regime-Aware-All-Weather-Portfolio) | 3 | 없음 ⚠ | 2026-06 | 금리차 외곽 국면 + VIX·신용 스트레스 트리거 + 유가 오버레이 |
| [cookfishbro/regime-switching-allocation](https://github.com/cookfishbro/regime-switching-allocation) | 1 | 없음 ⚠ | 2026-06 | 미래참조를 배제한 HMM 전술배분, 실제 ETF 표본외 검증·논문 포함 |
| [YuvrajChauhan-Fin/macro-liquidity-regime-strategy](https://github.com/YuvrajChauhan-Fin/macro-liquidity-regime-strategy) | 2 | 없음 ⚠ | 2026-03 | 글로벌 유동성 국면에 따른 주식 노출 조절 |
| [bspreston10/Macro-Regime-and-Allocation-Strategy-HMM](https://github.com/bspreston10/Macro-Regime-and-Allocation-Strategy-HMM) | 2 | 없음 ⚠ | 2025-05 | HMM 매크로 국면을 포트폴리오 구성에 반영 |
| [ParthaSarathiChakraborty/asset_allocation](https://github.com/ParthaSarathiChakraborty/asset_allocation) | 2 | 없음 ⚠ | 2025-06 | 물가·수익률곡선·PMI로 risk-on/off 예측, 주식/채권/현금 배분 |
| [JackDamato/macro-regime-allocation](https://github.com/JackDamato/macro-regime-allocation) | 3 | 없음 ⚠ | 2025-05 | 인플레이션 국면(HMM)별 S&P 섹터 배분 |
| [ZakariaGuemghor/macro-sector-rotation-investement-strategy](https://github.com/ZakariaGuemghor/macro-sector-rotation-investement-strategy) | 2 | 없음 ⚠ | 2025-10 | 매크로 국면별 섹터 수익률 실증 |
| [iamd26/Macro-economic-Regimes-and-Asset-Classes](https://github.com/iamd26/Macro-economic-Regimes-and-Asset-Classes) | 4 | 없음 ⚠ | 2020-08 | 1973~2013 성장·물가 환경별 주식·금·채권·원자재 성과(R) |
| [pauljhp/CondMacroAssetAlloc](https://github.com/pauljhp/CondMacroAssetAlloc) | 4 | GPL-3.0 | 2023-08 | 매크로 상태 인코딩 + 조건부 배분(HKU 석사 프로젝트) |
| [akassh9/rl-asset-allocation](https://github.com/akassh9/rl-asset-allocation) | 1 | MIT | 2025-06 | 매크로·금융 국면 탐지 + 강화학습 배분 |
| [Rosinco/dalio-machine](https://github.com/Rosinco/dalio-machine) | 2 | 없음 ⚠ | 2026-11 | Dalio 경제 기계 틀로 8개국 부채 사이클 지표 추적(배분 의사결정 보조) |
| [georgegkol/Macro-based-Asset-Allocation](https://github.com/georgegkol/Macro-based-Asset-Allocation) | 3 | 없음 ⚠ | 2025-03 | 섹터 ETF 클러스터링·예측 후 최소분산 구성 |

### B. LLM·에이전트 기반 매크로 배분
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [Bruce848647703/Atlas-MultiAsset-Advisor](https://github.com/Bruce848647703/Atlas-MultiAsset-Advisor) | 165 | Apache-2.0 | 2026-12 | DeepSeek 에이전트: 위험성향 진단, 멀티에셋 배분, 매크로·지정학 결합 |
| [chirindaopensource/agentic_architecture_for_institutional_asset_management](https://github.com/chirindaopensource/agentic_architecture_for_institutional_asset_management) | 16 | MIT | 2026-04 | Ang 외(2026) "Self-Driving Portfolio" 구현: 18개 자산군, BL·CAPE·HRP |
| [davidalmeida90/endowment-agent-investment](https://github.com/davidalmeida90/endowment-agent-investment) | 4 | MIT | 2026-09 | AI 에이전트가 가상 대학기금의 전술배분 보고서를 작성한 사례 |
| [BruceQuYX/Agentic-Portfolio](https://github.com/BruceQuYX/Agentic-Portfolio) | 1 | 없음 ⚠ | 2026-04 | 美林时钟 4분면 + LLM 정책 해석 → 중국 ETF 배분·월간 보고서 |
| [CUFEL-X/10-Q-Macro](https://github.com/CUFEL-X/10-Q-Macro) | 1 | 없음 ⚠ | 2026-02 | 위와 같은 Q-Macro 계열의 거시·정책 LLM ETF 배분 |
| [kiraraty/global-hunter](https://github.com/kiraraty/global-hunter) | 2 | MIT | 2026-04 | 글로벌 매크로·ETF 로테이션 리서치 에이전트(bull/bear 토론) |

### C. 올웨더·리스크 패리티·영구 포트폴리오
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [IdealAuror/all-weather-portfolio](https://github.com/IdealAuror/all-weather-portfolio) | 25 | AGPL-3.0 | 2026-09 | 중국판 올웨더, A주·채권·상품 ETF 2005~2026 백테스트 |
| [hxlog/balanced-portfolio](https://github.com/hxlog/balanced-portfolio) | 51 | Apache-2.0 | 2026-12 | 리스크 패리티 올웨더 관리·백테스트 웹 시스템 |
| [IanLKaplan/all_weather_portfolio](https://github.com/IanLKaplan/all_weather_portfolio) | 27 | Apache-2.0 | 2022-09 | 보수적 올웨더 변형 연구 노트북 |
| [quantskills/skill-dalio-all-weather](https://github.com/quantskills/skill-dalio-all-weather) | 3 | MIT | 2026-11 | A주 5자산 올웨더, 성장·물가 사분면 판정, 분기 리밸런싱 |
| [RichardLPS2048/all-weather-strategy](https://github.com/RichardLPS2048/all-weather-strategy) | 12 | MIT | 2026-08 | 리스크 패리티 + 모멘텀(JoinQuant) |
| [jfan1256/awf-ray-dalio](https://github.com/jfan1256/awf-ray-dalio) | 8 | MIT | 2024-09 | Dalio 올웨더 모사 백테스트 |
| [ericxuzhesheng/Relaxed-Risk-Parity-Research](https://github.com/ericxuzhesheng/Relaxed-Risk-Parity-Research) | 4 | MIT | 2026-11 | 중국 상장 글로벌 ETF 30개 완화 리스크 패리티, 논문 포함 |
| [convexfi/riskparity.py](https://github.com/convexfi/riskparity.py) | 327 | MIT | 2026-08 | 리스크 패리티 계산 라이브러리 |
| [dppalomar/riskParityPortfolio](https://github.com/dppalomar/riskParityPortfolio) | 122 | GPL-3.0 | 2022-11 | 리스크 패리티 R 패키지 |
| [jcrichard/pyrb](https://github.com/jcrichard/pyrb) | 133 | MIT | 2023-07 | 제약 조건부 리스크 버지팅 |

### D. 전술 자산배분(TAA)·모멘텀 전략
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [penny-vault/pvbt](https://github.com/penny-vault/pvbt) | 2 | Apache-2.0 | 2026-07 | 백테스트 엔진(Go). 아래 전략 저장소들의 기반 |
| [penny-vault/global-tactical-asset-allocation](https://github.com/penny-vault/global-tactical-asset-allocation) | 0 | Apache-2.0 | 2026-07 | GTAA |
| [penny-vault/vigilant-asset-allocation](https://github.com/penny-vault/vigilant-asset-allocation) | 1 | Apache-2.0 | 2026-07 | VAA |
| [penny-vault/defensive-asset-allocation](https://github.com/penny-vault/defensive-asset-allocation) | 0 | Apache-2.0 | 2026-07 | DAA |
| [penny-vault/bold-asset-allocation](https://github.com/penny-vault/bold-asset-allocation) | 0 | Apache-2.0 | 2026-07 | BAA |
| [penny-vault/hybrid-asset-allocation](https://github.com/penny-vault/hybrid-asset-allocation) | 0 | Apache-2.0 | 2026-07 | HAA |
| [penny-vault/protective-asset-allocation](https://github.com/penny-vault/protective-asset-allocation) | 0 | Apache-2.0 | 2026-07 | PAA |
| [penny-vault/global-equities-momentum](https://github.com/penny-vault/global-equities-momentum) | 0 | Apache-2.0 | 2026-07 | GEM |
| [penny-vault/accelerating-dual-momentum](https://github.com/penny-vault/accelerating-dual-momentum) | 0 | Apache-2.0 | 2026-07 | 가속 듀얼 모멘텀 |
| [penny-vault/permanent-portfolio](https://github.com/penny-vault/permanent-portfolio) | 0 | Apache-2.0 | 2026-07 | Harry Browne 영구 포트폴리오 |
| [penny-vault/growth-trend-timing](https://github.com/penny-vault/growth-trend-timing) | 0 | Apache-2.0 | 2026-07 | 성장·추세 타이밍 |
| [oronimbus/tactical-asset-allocation](https://github.com/oronimbus/tactical-asset-allocation) | 55 | MIT | 2024-12 | 여러 TAA·SAA 방식 비교 백테스트(pyTAA) |
| [aidaman01/trend-allocation-research-bot](https://github.com/aidaman01/trend-allocation-research-bot) | 11 | 확인 필요 | 2026-10 | Faber 추세추종 7개 ETF, 비용 반영, Alpaca 모의매매 |
| [mmoraschini/faber-taa](https://github.com/mmoraschini/faber-taa) | 7 | GPL-3.0 | 2023-02 | Faber TAA Streamlit 앱 |
| [xiqicpt/mebfaber_gtaa_model_backtest](https://github.com/xiqicpt/mebfaber_gtaa_model_backtest) | 1 | MIT | 2024-07 | Faber GTAA 재현·민감도 분석 |
| [skinnylegend17/vigilant-asset-allocation](https://github.com/skinnylegend17/vigilant-asset-allocation) | 5 | MIT | 2023-03 | Keller VAA 구현 |
| [Kim-Nam-Il/Vigilant-Asset-Allocation](https://github.com/Kim-Nam-Il/Vigilant-Asset-Allocation) | 9 | 없음 ⚠ | 2022-11 | VAA ETF 선택 노트북 |
| [AleksLi1/Accelerating_Dual_Momentum](https://github.com/AleksLi1/Accelerating_Dual_Momentum) | 4 | 없음 ⚠ | 2025-02 | 가속 듀얼 모멘텀 |
| [kamilkaczmareksolutions/gem-zi-checkup](https://github.com/kamilkaczmareksolutions/gem-zi-checkup) | 5 | 없음 ⚠ | 2026-10 | GEM ETF, 폴란드 실거래 비용·walk-forward |
| [DonaldPG/PyTAAA](https://github.com/DonaldPG/PyTAAA) | 7 | 없음 ⚠ | 2026-11 | TAA 추천 도구 |
| [Boulder-Investment-Technologies/lppls-ci_tactical_asset_allocation](https://github.com/Boulder-Investment-Technologies/lppls-ci_tactical_asset_allocation) | 84 | 없음 ⚠ | 2022-08 | LPPLS 버블 지표를 TAA에 활용 |

### E. 중국권: 美林时钟·大类资产配置·ETF 로테이션
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [bangbang8000-cell/quant-calendar](https://github.com/bangbang8000-cell/quant-calendar) | 7 | MIT | 2026-12 | 美林时钟 + 종목선정 + AI 평가(A주) |
| [JustinGongjj/merrill-clock-research](https://github.com/JustinGongjj/merrill-clock-research) | 0 | MIT | 2026-11 | 美林时钟 사분면 → ETF 백테스트·팩터 회귀 monorepo |
| [wecando-vip/macro-analysis](https://github.com/wecando-vip/macro-analysis) | 2 | MIT | 2026-09 | 매크로 모니터·美林时钟·자금흐름 정적 대시보드 |
| [yansongwel/etf-quant](https://github.com/yansongwel/etf-quant) | 21 | MIT | 2026-06 | 중국 ETF 멀티팩터·섹터 로테이션 플랫폼 |
| [henrywen98/asset-allocation](https://github.com/henrywen98/asset-allocation) | 1 | MIT | 2026-08 | 감내 손실폭 → ETF 조합(Claude Code skill) |
| [wbbyfd/UniversalRotation](https://github.com/wbbyfd/UniversalRotation) | 106 | Apache-2.0 | 2025-07 | Excel 기반 ETF·채권 등 로테이션 |
| [rickyall/wolfquant](https://github.com/rickyall/wolfquant) | 53 | 없음 ⚠ | 2018-03 | 大类资产配置 겸용 프레임워크(2018 이후 정지) |
| [PanyuLi/Asset-Allocation](https://github.com/PanyuLi/Asset-Allocation) | 12 | 없음 ⚠ | 2021-06 | 大类资产配置 (설명 거의 없음) |

### F. 한국
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [HongJunhyoung/Snowball](https://github.com/HongJunhyoung/Snowball) | 4 | MIT | 2026-10 | 자산배분 전략 백테스트 파이썬 패키지 |
| [hyunyulhenry/quant_cookbook](https://github.com/hyunyulhenry/quant_cookbook) | 68 | CC0-1.0 | 2023-01 | R 퀀트 포트폴리오 책(자산배분 포함) |
| [FinanceData/FinanceDataReader](https://github.com/FinanceData/FinanceDataReader) | 1,582 | MIT | 2026-05 | 국내외 시세·지표 수집 |
| [daehyub71/etf-portfolio-manager](https://github.com/daehyub71/etf-portfolio-manager) | 4 | 없음 ⚠ | 2025-06 | 국내 ETF 자산배분 관리 시스템 |
| [JiwookJung/asset_allocation_portpolio](https://github.com/JiwookJung/asset_allocation_portpolio) | 2 | Apache-2.0 | 2022-10 | 미국 ETF 자산배분 관리 유틸 |
| [hobinkwak/blacklitterman](https://github.com/hobinkwak/blacklitterman) | 5 | MIT | 2021-12 | ETF Black-Litterman |
| [gudtjrdltka/Korean_All_Weather_Portfolio](https://github.com/gudtjrdltka/Korean_All_Weather_Portfolio) | 1 | 없음 ⚠ | 2021-02 | 한국판 올웨더(설명 거의 없음) |
| [ai4tenlab/allweatheros](https://github.com/ai4tenlab/allweatheros) | 1 | 없음 ⚠ | 2026-11 | 올웨더·절세계좌 자산배분 블로그형 저장소 |

### G. 최적화·백테스트 도구
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [skfolio/skfolio](https://github.com/skfolio/skfolio) | 2,693 | BSD-3-Clause | 2026-12 | scikit-learn 방식 포트폴리오 최적화 |
| [dcajasn/Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib) | 4,636 | BSD-3-Clause | 2026-11 | 리스크 패리티·HRP·BL 등 최적화 |
| [PyPortfolio/PyPortfolioOpt](https://github.com/PyPortfolio/PyPortfolioOpt) | 6,196 | MIT | 2026-07 | 효율적 투자선·BL·HRP |
| [cvxgrp/cvxportfolio](https://github.com/cvxgrp/cvxportfolio) | 1,330 | GPL-3.0 | 2026-04 | 다기간 최적화·백테스트 |
| [ArturSepp/OptimalPortfolios](https://github.com/ArturSepp/OptimalPortfolios) | 103 | MIT | 2026-11 | 멀티에셋 구성·롤링 백테스트 |
| [fortitudo-tech/fortitudo.tech](https://github.com/fortitudo-tech/fortitudo.tech) | 316 | GPL-3.0 | 2026-10 | Entropy Pooling(매크로 view·스트레스) + CVaR |
| [pmorissette/bt](https://github.com/pmorissette/bt) | 3,046 | MIT | 2026-12 | 자산배분 전략 백테스트에 적합 |
| [pmorissette/ffn](https://github.com/pmorissette/ffn) | 2,703 | MIT | 2026-12 | 성과 분석 함수 |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | 22,837 | Apache-2.0 | 2026-12 | 범용 알고리즘 트레이딩 엔진 |
| [fbertram/TuringTrader](https://github.com/fbertram/TuringTrader) | 540 | AGPL-3.0 | 2026-05 | 백테스트 엔진(C#) |
| [mhallsmoore/qstrader](https://github.com/mhallsmoore/qstrader) | 3,494 | MIT | 2024-06 | ETF 포트폴리오 백테스트 엔진 |
| [rubetron/AssetAllocation](https://github.com/rubetron/AssetAllocation) | 33 | GPL-3.0 | 2023-11 | R 자산배분 백테스트 |
| [braverock/PortfolioAnalytics](https://github.com/braverock/PortfolioAnalytics) | 107 | 없음 ⚠ | 2026-10 | R 포트폴리오 최적화 |
| [dcelisgarza/PortfolioOptimisers.jl](https://github.com/dcelisgarza/PortfolioOptimisers.jl) | 32 | EUPL-1.2 | 2026-12 | Julia 최적화 |
| [lequant40/portfolio_allocation_js](https://github.com/lequant40/portfolio_allocation_js) | 186 | MIT | 2023-03 | JavaScript 배분 라이브러리 |
| [letianzj/QuantResearch](https://github.com/letianzj/QuantResearch) | 3,080 | MIT | 2023-08 | 전략 노트북 모음 |
| [ozanbayhan/portfolio-models](https://github.com/ozanbayhan/portfolio-models) | 1 | MIT | 2026-12 | 24개 최적화 모델, 웹·API·MCP 자체 호스팅 |
| [ranaroussi/quantstats](https://github.com/ranaroussi/quantstats) | 7,934 | Apache-2.0 | 2026-11 | 성과·위험 리포트 |

### H. 보유 관리·리밸런싱
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [ghostfolio/ghostfolio](https://github.com/ghostfolio/ghostfolio) | 9,815 | AGPL-3.0 | 2026-12 | 자산관리 웹앱 |
| [wealthfolio/wealthfolio](https://github.com/wealthfolio/wealthfolio) | 9,870 | AGPL-3.0 | 2026-12 | 로컬 우선 투자 트래커 |
| [portfolio-performance/portfolio](https://github.com/portfolio-performance/portfolio) | 4,192 | EPL-1.0 | 2026-12 | 성과·자산분류 추적 |
| [sarvjeets/lakshmi](https://github.com/sarvjeets/lakshmi) | 150 | MIT | 2026-11 | Bogleheads식 자산배분·리밸런싱 CLI |
| [dashed/rebalance-app](https://github.com/dashed/rebalance-app) | 61 | GPL-3.0 | 2023-08 | lazy portfolio 리밸런싱 계산기 |

### I. 데이터·목록
| 프로젝트 | ★ | 라이선스 | 최근 push | 내용 |
|---|--:|---|---|---|
| [mortada/fredapi](https://github.com/mortada/fredapi) | 1,681 | Apache-2.0 | 2026-01 | FRED/ALFRED(발표 시점 데이터) API |
| [akfamily/akshare](https://github.com/akfamily/akshare) | 23,564 | MIT | 2026-12 | 중국·글로벌 금융 데이터 |
| [JerBouma/FinanceDatabase](https://github.com/JerBouma/FinanceDatabase) | 9,694 | MIT | 2026-11 | ETF 포함 심볼 데이터베이스 |
| [JerBouma/FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) | 5,583 | MIT | 2026-12 | 재무·매크로 지표 계산 |
| [wilsonfreitas/awesome-quant](https://github.com/wilsonfreitas/awesome-quant) | 31,047 | 없음 ⚠ | 2026-12 | 퀀트 라이브러리 목록 |
| [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading) | 16,064 | 없음 ⚠ | 2026-11 | 전략·라이브러리 목록 |
| [thuquant/awesome-quant](https://github.com/thuquant/awesome-quant) | 5,756 | MIT | 2026-12 | 중국어 퀀트 자료 목록 |

### J. GitLab (gitlab.com)
| 프로젝트 | ★ | 라이선스 | 최근 활동 | 내용 |
|---|--:|---|---|---|
| [doctorj/quantitative-investing](https://gitlab.com/doctorj/quantitative-investing) | 2 | 없음/미감지 ⚠ | 2024-12 | 레버리지 ETF·몬테카를로·동적 배분 노트북 |
| [nikolasTsakiris/StockSight](https://gitlab.com/nikolasTsakiris/StockSight) | 1 | apache-2.0 | 2021-05 | 주식 분석·자산배분 ML 도구 |
| [aaylward/acdumo](https://gitlab.com/aaylward/acdumo) | 0 | 없음/미감지 ⚠ | 2025-01 | 가속 듀얼 모멘텀 신호 앱 |
| [King_tut/sample-strategy](https://gitlab.com/King_tut/sample-strategy) | 0 | mit | 2019-05 | ETF 9개 모멘텀 전략, Alpaca 연동 |
| [zach-myers/optimal-portfolio-rebalancing](https://gitlab.com/zach-myers/optimal-portfolio-rebalancing) | 0 | mit | 2026-09 | 최적제어 기반 리밸런싱(수업 프로젝트) |
| [sleire/lgportf](https://gitlab.com/sleire/lgportf) | 0 | 없음/미감지 ⚠ | 2021-08 | 국소 가우시안 상관 기반 배분(R) |
| [alensiljak/asset-allocation-webui](https://gitlab.com/alensiljak/asset-allocation-webui) | 0 | gpl-3.0 | 2019-01 | 자산배분 관리 웹 UI |
| [tomas.sundvall/dike](https://gitlab.com/tomas.sundvall/dike) | 0 | 없음/미감지 ⚠ | 2023-04 | 목표 비중 맞추는 거래 계산 |
| [ShahramRad/etfs_portfolio_optimization](https://gitlab.com/ShahramRad/etfs_portfolio_optimization) | 0 | 없음/미감지 ⚠ | 2025-11 | 유전 알고리즘 ETF 비중 최적화 |
| [neuron7x-group/kuramoto-cross-asset-falsification](https://gitlab.com/neuron7x-group/kuramoto-cross-asset-falsification) | 0 | 없음/미감지 ⚠ | 2026-07 | 교차자산 위상동조 가설 반증 연구 |
| [vcpawate/moneytree](https://gitlab.com/vcpawate/moneytree) | 0 | 없음/미감지 ⚠ | 2026-08 | 가족 ETF 포트폴리오·세금(인도) |

## 의견 / 해석
- 전략 규칙 비교: penny-vault 전략 모음(Apache-2.0) 또는 bt + fredapi 조합이 출발점으로 적합.
- 매크로 국면 설계 참고: GavinHuang0(발표 시점 데이터 사용), TTB10(MIT, UCITS ETF), oj0nathan(단순한 5자산 HMM).
- 국면 모델 백테스트는 미래참조(수정치 사용, 전 구간 학습) 여부를 먼저 확인해야 한다.

## 관련 페이지
- [[cash-20eok-tax-strategy]]
- [[account-tax-comparison]]

## 출처
- raw/data/20261203-oss-asset-allocation-search.tsv (GitHub/GitLab API, 2026-12-03)
