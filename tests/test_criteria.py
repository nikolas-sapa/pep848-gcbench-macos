"""Acceptance checks: rerun src/analyze.py then assert preregistered criteria and headline values."""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    subprocess.run([sys.executable, os.path.join(ROOT, "src", "analyze.py")], check=True, capture_output=True)
    crit = json.load(open(os.path.join(ROOT, "results", "criteria.json")))
    assert crit["exp001_verdict"] == "CONFIRMED", crit["exp001_verdict"]
    assert crit["exp001_passed_count"] == 3
    h = json.load(open(os.path.join(ROOT, "results", "headline_results.json")))
    d = h["incremental"]["deque"]["peak_rss_mb"]["mean"]; m = h["main"]["deque"]["peak_rss_mb"]["mean"]
    assert d / m > 10.0, (d, m)
    assert h["main"]["deque"]["peak_rss_mb"]["mean"] < 300
    bb = h["incremental"]["bigbuffers 200KB"]["peak_rss_mb"]["mean"] / h["main"]["bigbuffers 200KB"]["peak_rss_mb"]["mean"]
    assert bb > 9.0, bb
    assert h["incremental"]["migrations"]["peak_rss_mb"]["mean"] / h["main"]["migrations"]["peak_rss_mb"]["mean"] > 2.0
    # mechanism: periodic 20k bounds peak; plain leaves backlog
    import statistics as st
    runs = [json.loads(l) for l in open(os.path.join(ROOT, "results", "raw", "exp002_runs.jsonl"))]
    per = [r["rss_peak_mb"] for r in runs if r["mode"] == "periodic" and r.get("collect_every") == 20000]
    plain = [r["rss_peak_mb"] for r in runs if r["impl"] == "incremental" and r["mode"] == "plain"]
    assert len(per) == 3 and len(plain) == 3
    assert st.mean(per) < 250 and st.mean(plain) > 2500, (st.mean(per), st.mean(plain))
    print("all acceptance checks passed")


if __name__ == "__main__":
    main()
