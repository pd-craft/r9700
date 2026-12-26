#!/usr/bin/env python3
"""rowstat.py — n / mean / median / min / max of a field over JSONL result rows.

Use it to check a printed mean against its rows. It reads the rows themselves, so a mean of request rows is never
confused with a stored p50.

  rowstat.py FILE... --field F [--where K=V ...] [--prefix K=V ...] [--group K]

  rowstat.py campaigns/perf/2026-10-22-1406-vllm-sly-mxfp4-dflash/results/results.jsonl \\
      --field ttft_s --where kind=request --group label
"""
import argparse, json, statistics, sys


def add_arguments(ap):
    ap.add_argument("files", nargs="+", metavar="FILE")
    ap.add_argument("--field", action="append", required=True)
    ap.add_argument("--where", action="append", default=[], metavar="K=V")
    ap.add_argument("--prefix", action="append", default=[], metavar="K=V", help="field starts with V")
    ap.add_argument("--group", metavar="K")


def run(a):
    rows = []
    for path in a.files:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("{"):
                    rows.append(json.loads(line))
    for cond in a.where:
        k, v = cond.split("=", 1)
        rows = [r for r in rows if str(r.get(k)) == v]
    for cond in a.prefix:
        k, v = cond.split("=", 1)
        rows = [r for r in rows if str(r.get(k, "")).startswith(v)]
    groups = {}
    for r in rows:
        groups.setdefault(str(r.get(a.group)) if a.group else "all", []).append(r)
    if not groups:
        print("rowstat.py: no row matches", file=sys.stderr)
        return 1
    for g in sorted(groups):
        for field in a.field:
            vals = [r[field] for r in groups[g] if isinstance(r.get(field), (int, float))]
            if not vals:
                print(f"{g}\t{field}\tn=0")
                continue
            print(f"{g}\t{field}\tn={len(vals)}\tmean={statistics.fmean(vals):.4g}\t"
                  f"median={statistics.median(vals):.4g}\tmin={min(vals):.4g}\tmax={max(vals):.4g}\t"
                  f"values={[round(v, 3) for v in vals]}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(ap)
    sys.exit(run(ap.parse_args()))
