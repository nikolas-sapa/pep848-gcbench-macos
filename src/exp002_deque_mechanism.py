"""EXP-002: mechanism probe on the deque workload (Tim Peters test, as in gcbench revert_cases.py).

Variants:
  plain     - the unmodified workload (no intervention)
  periodic  - explicit gc.collect() every --collect-every iterations
  disabled  - gc.disable() for the loop; collect at the end

Records peak RSS, RSS trajectory samples, RSS immediately before/after a final
gc.collect(), GC collection counts and longest pause.
"""
import argparse
import gc
import json
import sys
import threading
import time
from collections import deque

sys.path.insert(0, "/Users/nikolassapalidis/Documents/Codex/2026-12-20/new-chat-2/work/research/2026-12-20-live-clock/data/gcbench_macos")
from _macrss import rss_mb  # noqa: E402


class SelfRef:
    def __init__(self, payload):
        self.payload = bytes(payload)
        self.me = self


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--iterations", type=int, default=1500000)
    p.add_argument("--payload", type=int, default=10000)
    p.add_argument("--mode", choices=("plain", "periodic", "disabled"), default="plain")
    p.add_argument("--collect-every", type=int, default=100000)
    p.add_argument("--sample-every", type=int, default=10000)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    longest = [0.0]
    started = [0.0]
    ncalls = [0]

    def cb(phase, info):
        if phase == "start":
            started[0] = time.perf_counter()
        else:
            ncalls[0] += 1
            longest[0] = max(longest[0], time.perf_counter() - started[0])

    gc.callbacks.append(cb)
    impl = gc.get_implementation() if hasattr(gc, "get_implementation") else "unknown"
    stats0 = gc.get_stats()
    base = rss_mb()["VmRSS"]
    if args.mode == "disabled":
        gc.disable()
    d = deque(maxlen=1000)
    peak = base
    samples = []
    t0 = time.perf_counter()
    explicit = 0
    for c in range(1, args.iterations + 1):
        d.append(SelfRef(args.payload))
        if args.mode == "periodic" and c % args.collect_every == 0:
            gc.collect()
            explicit += 1
        if c % args.sample_every == 0:
            cur = rss_mb()["VmRSS"]
            if cur > peak:
                peak = cur
            samples.append([c, round(cur, 1)])
    wall = time.perf_counter() - t0
    rss_end = rss_mb()["VmRSS"]
    if rss_end > peak:
        peak = rss_end
    stats_end = gc.get_stats()
    if args.mode == "disabled":
        gc.enable()
    t1 = time.perf_counter()
    collected_now = gc.collect()
    collect_s = time.perf_counter() - t1
    rss_after = rss_mb()["VmRSS"]
    stats1 = gc.get_stats()
    out = {
        "mode": args.mode, "impl": impl, "iterations": args.iterations,
        "payload": args.payload, "collect_every": args.collect_every if args.mode == "periodic" else None,
        "explicit_collects": explicit,
        "wall_s": round(wall, 3), "rss_base_mb": round(base, 1),
        "rss_peak_mb": round(peak, 1), "rss_end_mb": round(rss_end, 1),
        "rss_after_final_collect_mb": round(rss_after, 1),
        "final_collect_freed_mb": round(rss_end - rss_after, 1),
        "final_collect_returned_objs": collected_now,
        "final_collect_s": round(collect_s, 4),
        "gc_calls": ncalls[0], "gc_longest_ms": round(longest[0] * 1e3, 3),
        "gc_s": round(sum(s["duration"] for s in stats1) - sum(s["duration"] for s in stats0), 3),
        "gc_collected_during_run": sum(s["collected"] for s in stats_end) - sum(s["collected"] for s in stats0),
        "gc_collections_during_run": sum(s["collections"] for s in stats_end) - sum(s["collections"] for s in stats0),
        "gc_collected_total": sum(s["collected"] for s in stats1) - sum(s["collected"] for s in stats0),
        "gc_collections_total": sum(s["collections"] for s in stats1) - sum(s["collections"] for s in stats0),
        "samples": samples,
    }
    if args.json:
        print(json.dumps(out))
    else:
        for k, v in out.items():
            if k != "samples":
                print(f"{k}: {v}")


if __name__ == "__main__":
    main()
