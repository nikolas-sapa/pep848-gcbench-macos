"""Build LaTeX tables for the paper from raw JSON outputs."""
import collections
import json
import os
import statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "results", "raw")
OUT = os.path.join(ROOT, "paper", "tables")
os.makedirs(OUT, exist_ok=True)


def load_suite(path):
    d = collections.defaultdict(list)
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            if r.get("rc") == 0 and "label" in r:
                d[r["label"]].append(r)
    return d


def stat(d, label, key):
    vals = [r[key] for r in d.get(label, []) if key in r and isinstance(r[key], (int, float))]
    if not vals:
        return None
    return st.mean(vals), min(vals), max(vals), len(vals)


def fnum(v, dec=1):
    return f"{v:,.{dec}f}"


def main():
    main_d = load_suite(os.path.join(RAW, "exp001_pathology_main_r3.jsonl"))
    inc_d = load_suite(os.path.join(RAW, "exp001_pathology_inc_r3.jsonl"))
    leg_d = load_suite(os.path.join(RAW, "exp001_pathology_leg_r3.jsonl"))

    rows = [
        ("deque", "peak RSS (MB)", "peak_rss_mb", 1),
        ("deque", "garbage backlog (objects)", "backlog_max", 0),
        ("deque", "longest GC pause (ms)", "gc_max_ms", 1),
        ("deque", "run time (s)", "wall_s", 2),
        ("bigbuffers 200KB", "peak RSS (MB)", "peak_rss_mb", 1),
        ("bigbuffers 200KB", "allocated per collection (MB)", "mb_per_collection", 0),
        ("bigbuffers 4MB", "peak RSS (MB)", "peak_rss_mb", 1),
        ("migrations", "peak RSS (MB)", "peak_rss_mb", 1),
        ("migrations", "longest GC pause (ms)", "gc_max_ms", 1),
        ("migrations", "run time (s)", "wall_s", 2),
        ("doctree", "peak RSS (MB)", "peak_rss_mb", 1),
        ("doctree", "longest GC pause (ms)", "gc_max_ms", 1),
        ("doctree", "run time (s)", "wall_s", 2),
        ("ext_buffers_malloc", "peak RSS (MB)", "rss_peak_mb", 1),
        ("ext_buffers_malloc", "side-buffer peak (MB)", "side_peak_mb", 1),
        ("ext_buffers_malloc", "throughput (k ops/s)", "ops_per_s", -3),
        ("ext_buffers_pymem", "side-buffer peak (MB)", "side_peak_mb", 1),
        ("ext_buffers_pymem", "throughput (k ops/s)", "ops_per_s", -3),
        ("gen_frag sparse", "final RSS (MB)", "final_rss_mb", 1),
        ("gen_frag churn", "run time (s)", "wall_s", 2),
        ("gen_frag churn", "longest GC pause (ms)", "gc_ms_max", 1),
        ("hidden_refs", "peak RSS (MB)", "rss_peak_mb", 1),
        ("hidden_refs", "throughput (k ops/s)", "ops_per_s", -3),
        ("event_widgets runaway", "peak RSS (MB)", "rss_peak_mb", 1),
        ("container", "longest GC pause (ms)", "gc_ms_max", 1),
        ("c_globals", "throughput (k ops/s)", "ops_per_s", -3),
        ("py_globals", "throughput (k ops/s)", "ops_per_s", -3),
    ]
    lines = [r"\begin{tabular}{llrrrr}", r"\toprule",
             r"Benchmark & Metric & main (fork) & incremental & legacy option & inc/main \\", r"\midrule"]
    for label, metric, key, dec in rows:
        m = stat(main_d, label, key); i = stat(inc_d, label, key); l = stat(leg_d, label, key)
        if not m or not i:
            continue
        def fmt(s):
            if not s: return "--"
            v = s[0]
            if dec < 0: v = v / (10 ** (-dec))
            return fnum(v, 1 if dec < 0 else dec)
        ratio = i[0] / m[0] if m[0] else float("nan")
        esc = lambda x: x.replace("_", "\\_")
        lines.append(f"{esc(label)} & {esc(metric)} & {fmt(m)} & {fmt(i)} & {fmt(l)} & {ratio:.2f}$\\times$ \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    open(os.path.join(OUT, "exp001.tex"), "w").write("\n".join(lines) + "\n")

    # EXP-002 table
    runs = collections.defaultdict(list)
    for line in open(os.path.join(RAW, "exp002_runs.jsonl")):
        r = json.loads(line)
        key = {"incremental/plain": "incremental, plain", "incremental/periodic/20000": "incremental, collect every 20k",
               "incremental/periodic/100000": "incremental, collect every 100k", "unknown/plain": "main, plain"}[
            f"{r['impl']}/{r['mode']}" + (f"/{r['collect_every']}" if r.get("collect_every") else "")]
        runs[key].append(r)
    order = ["main, plain", "incremental, plain", "incremental, collect every 100k", "incremental, collect every 20k"]
    l2 = [r"\begin{tabular}{lrrrrr}", r"\toprule",
          r"Configuration & peak RSS (MB) & wall (s) & longest pause (ms) & collected in run & freed at end (MB) \\", r"\midrule"]
    for k in order:
        rs = runs[k]
        def mm(f):
            v = [r[f] for r in rs]
            return f"{st.mean(v):,.0f}" if f == "gc_collected_during_run" else f"{st.mean(v):,.1f}"
        l2.append(f"{k} & {mm('rss_peak_mb')} & {mm('wall_s')} & {mm('gc_longest_ms')} & {mm('gc_collected_during_run')} & {mm('final_collect_freed_mb')} \\\\")
    l2 += [r"\bottomrule", r"\end{tabular}"]
    open(os.path.join(OUT, "exp002.tex"), "w").write("\n".join(l2) + "\n")

    # EXP-003 table: preregistered sweep (single runs) + exploratory repeats
    sw = collections.defaultdict(dict)
    for line in open(os.path.join(RAW, "exp003_sweep.jsonl")):
        r = json.loads(line); sw[r["config"]][r["workload"]] = r
    rep = collections.defaultdict(list)
    for line in open(os.path.join(RAW, "exp003_repeats.jsonl")):
        r = json.loads(line); rep[(r["config"], r["workload"])].append(r)
    l3 = [r"\begin{tabular}{lrrrrrrrr}", r"\toprule",
          r" & \multicolumn{4}{c}{deque} & \multicolumn{4}{c}{migrations} \\",
          r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
          r"thresholds & peak RSS & pause & backlog & wall & peak RSS & pause & backlog & wall \\", r"\midrule"]
    for cfg in ["default", "t1=2", "t1=4", "t1=20", "t1=40", "t0=500", "t0=8000", "t1=40,t0=8000"]:
        d = sw.get(cfg, {})
        if "deque" not in d or "migrations" not in d: continue
        a, b = d["deque"], d["migrations"]
        l3.append(f"{cfg} & {a['peak_rss_mb']:,.0f} & {a['gc_max_ms']:.1f} & {a['backlog_max']:,} & {a['wall_s']:.2f} & {b['peak_rss_mb']:,.0f} & {b['gc_max_ms']:.1f} & {b['backlog_max']} & {b['wall_s']:.2f} \\\\")
    l3.append(r"\midrule")
    for cfg in ["t0=500,t1=2", "t0=200,t1=2"]:
        a = rep[(cfg, "deque")]; b = rep[(cfg, "migrations")]
        def mean(rs, f): return st.mean([r[f] for r in rs])
        l3.append(f"{cfg} (3 runs) & {mean(a,'peak_rss_mb'):,.1f} & {mean(a,'gc_max_ms'):.1f} & {mean(a,'backlog_max'):,.0f} & {mean(a,'wall_s'):.2f} & {mean(b,'peak_rss_mb'):,.1f} & {mean(b,'gc_max_ms'):.1f} & {mean(b,'backlog_max'):.0f} & {mean(b,'wall_s'):.2f} \\\\")
    l3 += [r"\bottomrule", r"\end{tabular}"]
    open(os.path.join(OUT, "exp003.tex"), "w").write("\n".join(l3) + "\n")
    print("tables written")


if __name__ == "__main__":
    main()
