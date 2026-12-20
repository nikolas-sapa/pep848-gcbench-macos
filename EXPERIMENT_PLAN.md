# EXPERIMENT_PLAN — PEP 848 incremental GC: independent macOS/arm64 replication and decomposition

Status: PREREGISTERED 2026-12-20, before any full-size measurement.
Smoke test only (20,000 deque iterations) informed feasibility, not pass criteria.

## Candidate
C4-03. Claim under test: "PEP 848's incremental generational GC delivers a net
performance improvement for CPython 3.16 rather than trading modest average wins for
severe worst-case runtime and resident-memory regressions."

## Objects
- Code under test: github.com/markshannon/cpython, branch incremental-gc,
  commit 91b7749df68b435664cd1aa00af28f46a21f06c1 ("Reference implementation for new
  generational, incremental GC"), cloned 2026-12-20.
- Harness: github.com/Yhg1s/cpython, branch ftgc-benchmarks, commit
  ed994b47a26e8c5c46b931155359d940b669cc76, directory Tools/gcbench, copied to
  data/gcbench_harness (pristine) and data/gcbench_macos (macOS RSS shim only).
- Build: ./configure (no PGO, default flags) + make -j8, Apple clang 21.0.0,
  macOS 27.0.0 arm64 (Darwin 27.0.0), 8 cores, 16 GB RAM.
- Configurations compared in the SAME binary:
  INC = -X gc=incremental (default), LEG = -X gc=legacy.
  Confound excluded: compiler, build flags, allocator, OS. The legacy collector in this
  branch is the pre-existing generational collector retained as an option (PEP 848,
  "The existing generational collector will remain available as an option").
  Limitation: LEG is the branch's retained legacy code, not a separately built main;
  a cross-build comparison against main is NOT part of this preregistration.

## EXP-001 — Cross-platform replication of the reported regressions
Hypothesis H1: on macOS/arm64 with the same binary, INC shows materially higher peak RSS
than LEG on the large-payload cyclic-garbage workloads (deque, bigbuffers 200KB), in the
same direction as the Linux numbers reported by T. Wouters on discuss.python.org/t/109214/5
(2026-10-16: deque peak RSS 241 -> 2634 MB, +992%; bigbuffers 200KB 206 -> 2021 MB, +881%;
migrations 279 -> 570 MB, +105%; deque runtime +75%; docs build longest pause 3405 -> 10.9 ms).

Procedure: PATH-shimmed `suite.py --python <wrapper> --tier pathology --repeat R --out <jsonl>`
for INC and LEG; wrapper only adds -X gc=<mode>. Each benchmark runs in its own process.

Numeric pass criteria (replication CONFIRMED if at least two of the three hold):
- deque: median peak_rss_mb(INC)/peak_rss_mb(LEG) >= 2.0
- bigbuffers 200KB: median peak_rss_mb(INC)/peak_rss_mb(LEG) >= 2.0
- migrations: median peak_rss_mb(INC)/peak_rss_mb(LEG) >= 1.5
Strong replication if any ratio >= 5.0.
Numeric failure criteria (replication REFUTED on this host):
- all three ratios < 1.2.
Secondary (reported, no pass/fail): longest GC pause (gc_ms_max / young_ms_max), wall time,
backlog_max, collected, rss_peak_mb for every suite entry.

## EXP-002 — Mechanism: delayed reclamation vs allocator retention
Hypothesis H2: the INC peak-RSS excess is dominated by uncollected cyclic garbage that the
incremental old-generation scan has not yet reclaimed (reclamation backlog), not by memory
the allocator fails to return after collection.
Tests on deque (full size) and bigbuffers 200KB:
(a) periodic explicit gc.collect() every K iterations bounds peak RSS near LEG;
(b) gc.disable() yields peak RSS >= INC;
(c) after the workload ends, one gc.collect() drops RSS toward LEG (memory is returnable);
(d) harness backlog_max (uncollected garbage objects) is higher for INC than LEG.
Falsification: if (a) does not reduce INC peak RSS below 1.5x LEG while (c) shows RSS is not
returned, H2 is refuted and allocator retention is the better explanation.

## EXP-003 — Threshold sweep: is there a Pareto setting?
Knobs (branch Doc/library/gc.rst): threshold0 = nursery threshold (default 2000);
threshold1 = number of aging spaces = (t1+1)/2 (default 10 -> 5 spaces);
threshold2 = old-generation thresholds (default 10).
Sweep on deque and migrations: t1 in {2,4,10,20,40} and t0 in {500,2000,8000}; record peak
RSS and longest pause.
Question: does any setting reduce peak RSS blowup to <1.5x LEG while keeping the longest
pause below LEG's? If none: no Pareto improvement found on these workloads (negative result).
If yes: report the frontier.

## Negative controls
- json_churn: acyclic garbage only; automatic collections should not trigger; INC and LEG
  should be similar. A large difference here would indicate a harness or host artifact.
- c_globals vs py_globals pair.
- Repeat runs (R>=3) on headline workloads; report medians and ranges.

## Non-goals
- No claim about Linux/x86 behavior beyond citing Wouters' numbers.
- No pyperformance/Sphinx real-application benchmark in this preregistration (network-bound
  installs); treated as follow-up.
- No claim that PEP 848 should be rejected or accepted; only measurements and mechanism.
