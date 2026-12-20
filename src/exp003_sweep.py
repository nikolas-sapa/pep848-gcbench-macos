"""EXP-003: threshold sweep on deque and migrations (incremental collector), via sitecustomize env hooks."""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HB = os.path.join(ROOT, "harness_bin")
HARNESS = os.path.join(ROOT, "data", "gcbench_macos")
SITEHOOK = os.path.join(ROOT, "sitehook")
OUT = os.path.join(ROOT, "results", "raw", "exp003_sweep.jsonl")

CONFIGS = [
    ("default", {}),
    ("t1=2", {"GC_T1": "2"}),
    ("t1=4", {"GC_T1": "4"}),
    ("t1=20", {"GC_T1": "20"}),
    ("t1=40", {"GC_T1": "40"}),
    ("t0=500", {"GC_T0": "500"}),
    ("t0=8000", {"GC_T0": "8000"}),
    ("t1=40,t0=8000", {"GC_T1": "40", "GC_T0": "8000"}),
]
WORKLOADS = [
    ("deque", ["revert_cases.py", "deque", "--iterations", "1500000"]),
    ("migrations", ["revert_cases.py", "migrations", "--steps", "300"]),
]


def main():
    py = os.path.join(HB, "python_incgc")
    env0 = dict(os.environ)
    env0["PATH"] = HB + os.pathsep + env0.get("PATH", "")
    env0["PYTHONPATH"] = SITEHOOK
    with open(OUT, "w") as out:
        for name, kv in CONFIGS:
            for wl, argv in WORKLOADS:
                env = dict(env0)
                env.update(kv)
                cp = subprocess.run([py, *argv], cwd=HARNESS, env=env, capture_output=True, text=True)
                rec = {"config": name, "env": kv, "workload": wl, "rc": cp.returncode}
                try:
                    rec.update(json.loads(cp.stdout.strip().splitlines()[-1]))
                except Exception as e:
                    rec["parse_error"] = str(e)
                    rec["stdout_tail"] = cp.stdout[-300:]
                    rec["stderr_tail"] = cp.stderr[-300:]
                out.write(json.dumps(rec) + "\n")
                out.flush()
                print(name, wl, rec.get("rc"), rec.get("peak_rss_mb"), rec.get("gc_max_ms"), rec.get("backlog_max"), rec.get("wall_s"), flush=True)


if __name__ == "__main__":
    main()
