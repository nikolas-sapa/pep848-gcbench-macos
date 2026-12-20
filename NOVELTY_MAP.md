# NOVELTY_MAP

## Selected project: C4-03 PEP 848 incremental GC

| Prior work | Date | Exact contribution | Overlap | Remaining contribution |
|---|---|---|---|---|
| PEP 848 (Mark Shannon) | 2026-09-16, mod 2026-09-29 | Proposal: generational + incremental cyclic GC; 3-5% pyperformance gain; pauses up to 100x lower; peak memory may rise for small/short-lived heaps; legacy collector kept as option | Defines design and headline claims | Independent test of claims outside authors environment; mechanism; thresholds |
| T. Wouters, discuss.python.org/t/109214/5 | 2026-10-16 | Branch-vs-main gcbench numbers on Linux: deque +75% time, peak RSS 241->2634 MB; bigbuffers 200KB 206->2021 MB; migrations 279->570 MB; docs build longest pause 3405->10.9 ms; many p99 regressions and wins | The regressions are already public | macOS/arm64 replication in the SAME binary and against fork-point main; causal decomposition; threshold sweep; caveat that -X gc=legacy is not main |
| M. Shannon, discuss.python.org/t/109214/6 | 2026-10-16 | Response: memory increases a bit worrying; p99 regressions framed as tradeoff for shorter long pauses | Public acknowledgment | Quantified tradeoff frontier (RSS vs longest pause) under threshold sweep |
| Yhg1s/cpython Tools/gcbench (ftgc-benchmarks) | fetched 2026-12-20 | Public harness behind the numbers; workload definitions and primary results | Same harness | Port to macOS (RSS shim, dynamic_lookup) in a separate copy; run on Apple Silicon |
| Earlier reverts gh-124567, gh-124717, gh-148726 (described in revert_cases.py docstring) | 3.13, 3.14.5/3.15 | Incremental collector reverted twice for Sphinx slowdown and Django migrate memory blowup | Shows this failure class is recurrent | Shows the new generational design still exhibits reclamation-lag growth on deque-class workloads on macOS |

Specialist answer (what is learned that the five closest works do not already say):
1. The reclamation-lag regressions are not Linux/x86-specific: on macOS 27 arm64 with the same binary they reproduce at nearly the same magnitude (deque 10.4x, bigbuffers 200KB 9.6x, migrations 2.0x, ext_buffers side memory 19.8x vs fork-point main).
2. The growth is a reclamation backlog: periodic explicit full collections bound peak RSS at ~243 MB (20k interval) versus ~2.9 GB unmodified, and are faster on this workload; gc.disable() gives the same peak as automatic incremental mode at equal iterations.
3. RSS is not returned to the OS after a final full collection (only ~25-55 MB of ~2.8 GB), so memory is reusable but retained by the allocator; peak RSS is driven by backlog, not by lack of return.
4. -X gc=legacy in this branch is NOT a main baseline: it uses the branch memory-based young trigger (default threshold0=2000) and reproduces neither main deque (277 MB) nor main bigbuffers 200KB (225 MB) numbers. Any audit using it as control would overstate the baseline.

## Finalist C1-01 leanVM/Hegota (not selected)
Prior: EF blog PQAI #2 (2026-12-08); leanVM README (128-bit ROM, 64-bit QROM); PR #1160 merged 2026-12-13 with bound (Q+2^14)/2^128 + (Q+2^14)^2/2^255; soundcalc. Overlap: the QROM gap is stated in the project README. Remaining would be an independent bound evaluation and QROM analysis; rejected as comment-level with high error exposure.

## Finalist C3-01 ARC-AGI RHAE (not selected)
Prior: ARC Prize scoring docs (RHAE formula; limited outlier influence claim); leaderboard (ranks only). No independent sensitivity audit found. Remaining would be stress test; public data lacks per-level action counts, so empirical part would be synthetic. Rejected.

## Alternate C4-02 IEEE P3109 vs OCP MX E4M3 (not selected)
Prior: P3109 Interim Report v4.0 (2026-06-26); OCP MX v1.0. Difference is definitional; exhaustive crosswalk is a useful ledger but not a contested empirical claim. Not selected.
