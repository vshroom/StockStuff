"""python -m stockstuff <command> ...   (run with -h for help)"""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime

from .config import DEFAULT_UNIVERSE, RUNS_DIR


def _params(pairs: list[str]) -> dict:
    out = {}
    for p in pairs or []:
        k, _, v = p.partition("=")
        try:
            out[k] = json.loads(v)
        except json.JSONDecodeError:
            out[k] = v
    return out


def _symbols(s: str | None) -> list[str]:
    return [x.strip().upper() for x in s.split(",")] if s else list(DEFAULT_UNIVERSE)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="stockstuff")
    sub = ap.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fetch", help="download minute bars into data/bars/")
    f.add_argument("--symbols", help="comma list (default: the universe in config.py)")
    f.add_argument("--start", required=True, help="YYYY-MM-DD")
    f.add_argument("--end", help="YYYY-MM-DD (default: yesterday)")
    f.add_argument("--feed", choices=["sip", "iex"])

    b = sub.add_parser("backtest", help="backtest a strategy on cached bars")
    b.add_argument("--strategy", default="orb")
    b.add_argument("--symbols")
    b.add_argument("--start")
    b.add_argument("--end")
    b.add_argument("--param", action="append", help="key=value, repeatable")
    b.add_argument("--equity", type=float, default=100_000)
    b.add_argument("--slippage-bps", type=float, default=2.0)
    b.add_argument("--name", help="label for data/runs/<stamp>-<name>/")

    p = sub.add_parser("paper", help="trade the strategy on the Alpaca paper account today")
    p.add_argument("--strategy", default="orb")
    p.add_argument("--symbols")
    p.add_argument("--param", action="append")

    r = sub.add_parser("report", help="fills and P&L for a day, from the broker")
    r.add_argument("--date", default=str(date.today()))

    sub.add_parser("list", help="list strategies and their default params")

    a = ap.parse_args(argv)

    if a.cmd == "list":
        from .strategies import REGISTRY
        for name, cls in REGISTRY.items():
            print(f"{name}: {cls.DEFAULTS}")
        return 0

    if a.cmd == "fetch":
        from .data import fetch
        fetch(_symbols(a.symbols), a.start, a.end, a.feed)
        return 0

    if a.cmd == "backtest":
        from .backtest import CostModel, run_backtest
        from .data import load
        from .metrics import format_metrics
        syms = _symbols(a.symbols)
        frames = {s: load(s, a.start, a.end) for s in syms}
        params = _params(a.param)
        res = run_backtest(a.strategy, params, frames, start_equity=a.equity,
                           cost=CostModel(slippage_bps=a.slippage_bps))
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        out = RUNS_DIR / f"{stamp}-{a.name or a.strategy}"
        out.mkdir(parents=True, exist_ok=True)
        res.trades.to_csv(out / "trades.csv", index=False)
        res.equity.to_csv(out / "equity.csv")
        meta = dict(strategy=a.strategy, params=params, symbols=syms, start=a.start, end=a.end,
                    equity=a.equity, slippage_bps=a.slippage_bps, metrics=res.metrics)
        (out / "run.json").write_text(json.dumps(meta, indent=2, default=str))
        print(f"{a.strategy} {params or '(defaults)'} on {','.join(syms)} {a.start or ''}..{a.end or ''}")
        print(format_metrics(res.metrics))
        print(f"  saved            {out}")
        return 0

    if a.cmd == "paper":
        from .paper import run
        run(a.strategy, _params(a.param), _symbols(a.symbols))
        return 0

    if a.cmd == "report":
        from .paper import report
        print(report(a.date))
        return 0
    return 1
