import argparse

from . import backtest, fetch, report


def main():
    steps = {"fetch": fetch.run, "backtest": backtest.run, "report": report.run}
    parser = argparse.ArgumentParser(prog="macro_etf_rebalance")
    parser.add_argument("step", choices=[*steps, "all"])
    chosen = parser.parse_args().step
    for name, step in steps.items():
        if chosen in (name, "all"):
            step()


main()
