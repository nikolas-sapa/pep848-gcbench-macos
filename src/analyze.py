"""Aggregate gcbench pathology results for the three configurations and evaluate preregistered criteria."""
import collections
import json
import os
import statistics as st
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "results", "raw")

FILES = {
    "main": os.path.join(RAW, "exp001_pathology_main_r3.jsonl"),
    "incremental": os.path.join(RAW, "exp001_pathology_inc_r3.jsonl"),
    "legacy_option": os.path.join(RAW, "exp001_pathology_leg_r3.jsonl"),
}

METRICS = ["peak_rss_mb", "rss_peak_mb", "backlog_max", "gc_ms_max", "gc_max_ms", "wall_s",
           "side_peak_mb", "mb_per_collection", "ops_per_s", "throughput_ops_s", "full_collections",
           "young_collections", "collected", "final_collect_ms", "rss_before_mb", "rss_after_mb",
           "final_rss_mb", "leaked_holders", "gc_s", "process_s"]


def load(path):
    d = collections.defaultdict(list)
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            if r.get("rc") == 0 and "label" in r:
                d[r["label"]].append(r)
    return d


def summarize(rs):
    out = {"runs": len(rs)}
    for k in METRICS:
        vals = [r[k] for r in rs if k in r and isinstance(r[k], (int, float))]
        if vals:
            out[k] = {"mean": st.mean(vals), "min": min(vals), "max": max(vals), "median": st.median(vals), "n": len(vals)}
    return out


def main():
    data = {name: load(p) for name, p in FILES.items()}
    summary = {name: {lab: summarize(rs) for lab, rs in d.items()} for name, d in data.items()}
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "headline_results.json"), "w") as f:
        json.dump(summary, f, indent=1)

    # Preregistered criteria (EXP-001)
    crit = [("deque", "peak_rss_mb", 2.0), ("bigbuffers 200KB", "peak_rss_mb", 2.0), ("migrations", "peak_rss_mb", 1.5)]
    checks = {}
    for lab, key, thr in crit:
        m = summary["main"][lab][key]["median"]
        i = summary["incremental"][lab][key]["median"]
        checks[f"{lab}:{key}"] = {"main_median": m, "incremental_median": i, "ratio_inc_over_main": i / m, "threshold": thr, "pass": i / m >= thr}
    passed = sum(1 for c in checks.values() if c["pass"])
    verdict = "CONFIRMED" if passed >= 2 else ("REFUTED" if all(c["ratio_inc_over_main"] < 1.2 for c in checks.values()) else "INCONCLUSIVE")
    out = {"exp001_criteria": checks, "exp001_passed_count": passed, "exp001_verdict": verdict}

    # Markdown table for headline benchmarks
    labels = ["deque", "bigbuffers 200KB", "bigbuffers 4MB", "migrations", "doctree",
              "ext_buffers_malloc", "ext_buffers_pymem", "gen_frag sparse", "gen_frag churn",
              "gen_frag churn acyclic", "hidden_refs", "c_globals", "py_globals", "event_widgets runaway"]
    lines = ["| benchmark | metric | main (fork) | incremental | legacy option | inc/main |", "|---|---|---|---|---|---|"]
    def fmt(v):
        if v is None: return "-"
        return f"{v:,.1f}" if abs(v) >= 100 else f"{v:.2f}" if abs(v) < 10 else f"{v:,.1f}"
    for lab in labels:
        for key in ("peak_rss_mb", "rss_peak_mb", "side_peak_mb", "backlog_max", "gc_ms_max", "gc_max_ms", "wall_s", "ops_per_s", "final_collect_ms", "final_rss_mb"):
            vals = {}
            for name in ("main", "incremental", "legacy_option"):
                s = summary.get(name, {}).get(lab, {}).get(key)
                vals[name] = s["mean"] if s else None
            if vals["main"] is None or vals["incremental"] is None:
                continue
            ratio = vals["incremental"] / vals["main"] if vals["main"] else float("nan")
            lines.append(f"| {lab} | {key} | {fmt(vals['main'])} | {fmt(vals['incremental'])} | {fmt(vals['legacy_option'])} | {ratio:.2f}x |")
    with open(os.path.join(ROOT, "results", "tables", "pathology_table.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    out["table_lines"] = len(lines)
    with open(os.path.join(ROOT, "results", "criteria.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["exp001_criteria"], indent=1))
    print("verdict:", verdict)


if __name__ == "__main__":
    main()
