"""Render the two self-contained HTML pages from the project database."""

import json
import shutil
from pathlib import Path

from . import config

TEMPLATES = Path(__file__).resolve().parent / "templates"


def rows(con, sql):
    cursor = con.execute(sql)
    names = [d[0] for d in cursor.description]
    return [dict(zip(names, row)) for row in cursor]


def backtest_data(con):
    data = {name: rows(con, f"SELECT * FROM {name} ORDER BY {order}") for name, order in (
        ("strategy", "position"), ("frequency", "position"), ("metric", "position"), ("asset", "rowid"), ("regime", "rowid"),
        ("regime_monthly", "month"), ("strategy_weight", "rowid"), ("current_target", "rowid"), ("metric_value", "rowid"),
        ("yearly_return", "year"), ("rebalance", "month"), ("rebalance_weight", "rowid"), ("final_weight", "rowid"), ("limitation", "number"))}
    data["meta"] = {r["key"]: r["value"] for r in rows(con, "SELECT * FROM meta")}
    curves = {}
    for strategy, frequency, month, value, drawdown in con.execute("SELECT * FROM equity ORDER BY strategy, frequency, month"):
        curve = curves.setdefault(f"{strategy}|{frequency}", {"value": [], "drawdown": []})
        curve["value"].append(round(value, 2))
        curve["drawdown"].append(round(drawdown, 3))
    data["curves"] = curves
    data["months"] = [r[0] for r in con.execute("SELECT DISTINCT month FROM equity ORDER BY month")]
    return data


def database_data(con):
    tables = []
    for table in rows(con, "SELECT table_name AS name, description FROM table_description ORDER BY position"):
        columns = rows(con, f"SELECT column_name AS name, unit, description FROM column_description WHERE table_name='{table['name']}' ORDER BY position")
        names = ", ".join(c["name"] for c in columns)
        table["columns"] = columns
        table["rows"] = [[round(v, 6) if isinstance(v, float) else v for v in row] for row in con.execute(f"SELECT {names} FROM {table['name']}")]
        tables.append(table)
    return {"tables": tables, "file": config.DB_PATH.name}


def render(template, data):
    text = (TEMPLATES / template).read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")
    return text.replace("/*STYLE*/", (TEMPLATES / "style.css").read_text(encoding="utf-8")).replace("/*DATA*/null", payload)


def run(path=None, out=None):
    from . import schema

    path, out = path or config.DB_PATH, out or config.REPORT_DIR
    if not path.exists():
        raise SystemExit(f"{path} 가 없습니다. 먼저 make fetch backtest 를 실행하세요.")
    con = schema.connect(path)
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='equity'").fetchone():
        raise SystemExit("백테스트 결과가 없습니다. 먼저 make backtest 를 실행하세요.")
    out.mkdir(parents=True, exist_ok=True)
    for name, data in (("index.html", backtest_data(con)), ("db.html", database_data(con))):
        (out / name).write_text(render(name, data), encoding="utf-8")
        print(f"작성: {out / name} ({(out / name).stat().st_size / 1024:,.0f} KB)")
    shutil.copyfile(TEMPLATES / "favicon.svg", out / "favicon.svg")
    con.close()
