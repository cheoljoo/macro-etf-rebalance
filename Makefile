# macro-etf-rebalance — 모든 명령은 uv 로 실행한다 (`make` 만 치면 도움말).
.DEFAULT_GOAL := help

UV ?= uv
PY = $(UV) run --quiet python -B
APP = $(PY) -m macro_etf_rebalance
PORT ?= 8765

.PHONY: help check-uv all fetch backtest html test open serve clean

help: ## 이 도움말
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  make %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

check-uv:
	@command -v $(UV) >/dev/null || { echo "uv 가 없습니다: https://docs.astral.sh/uv/getting-started/installation/"; exit 2; }

all: check-uv ## 가격 가져오기 -> 백테스트 -> HTML
	$(APP) all

fetch: check-uv ## market-data-hub 에서 ETF 월별 가격·거시지표를 가져와 data/macro_etf.db 에 저장
	$(APP) fetch

backtest: check-uv ## 저장된 자료로 백테스트하고 결과를 DB 에 저장
	$(APP) backtest

html: check-uv ## DB 로 reports/index.html, reports/db.html 만들기
	$(APP) report

test: check-uv ## 테스트
	$(PY) -m unittest discover -s tests

open: ## 백테스트 결과 HTML 열기
	@test -f reports/index.html || { echo "먼저 make all"; exit 2; }
	xdg-open reports/index.html

serve: check-uv ## reports/ 를 http://127.0.0.1:8765 로 보기 (PORT=번호)
	$(PY) -m http.server $(PORT) --bind 127.0.0.1 --directory reports

clean: ## 만든 DB·HTML·가상환경 삭제 (market-data-hub 는 건드리지 않음)
	rm -rf data/macro_etf.db reports .venv
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
