# PEP 848 incremental GC: independent macOS/arm64 replication and decomposition

Research artifact, 2026-12-20. Independent replication of the cyclic-GC regressions reported
for the CPython 3.16 incremental-GC reference implementation (PEP 848), plus mechanism
experiments and a threshold sweep. CPU-only, reproducible from pinned commits.

## Status
- Candidate C4-03, reclassified from the 10/10 search as a lower-impact research project.
- Preregistration: EXPERIMENT_PLAN.md (written before full-size measurements).
- Scores: SCORECARD.md. Publication: local only; no outward-facing action taken.

## Pinned inputs
- Code under test: markshannon/cpython branch incremental-gc, commit 91b7749df68b435664cd1aa00af28f46a21f06c1.
- Baseline: cpython main at the branch fork point a6ad448237755cfd2d52d6002f7c38f5f67b5ab2 (parent of 91b7749).
- Harness: Yhg1s/cpython branch ftgc-benchmarks, commit ed994b47a26e8c5c46b931155359d940b669cc76, Tools/gcbench.
  Pristine copy in data/gcbench_harness (checksums in data/checksums.txt); runnable macOS port in data/gcbench_macos.

## Directory map
- PROJECT_STATE.md, CANDIDATES.md, DECISION_LOG.md, NOVELTY_MAP.md, SOURCE_LEDGER.csv, EXPERIMENT_PLAN.md, SCORECARD.md, SUBMISSION_LOG.md
- scouting/ : five scout dossiers (66 candidates) and raw fetched pages/PDFs
- src/ : experiment drivers (exp002_deque_mechanism.py, exp003_sweep.py, analyze.py, make_paper_tables.py)
- data/ : harness copies, checksums
- results/raw/ : raw JSONL per run; results/tables/ : derived tables; results/headline_results.json
- paper/ : LaTeX source, references, PDF
- reproduction/reproduce.sh : end-to-end rebuild and rerun

## Quick reproduction
See reproduction/reproduce.sh. Summary: build both interpreters (configure + make), build the
harness extension, then run suite.py for main, incremental and legacy option with --repeat 3,
then exp002 and exp003 drivers, then src/analyze.py and src/make_paper_tables.py.

## macOS port (documented deviation from Linux harness)
The public harness reads /proc/self/status and assumes Linux ru_maxrss units. In data/gcbench_macos
only: _macrss.py added (Mach task_info for current and peak RSS); gcstats.py, revert_cases.py and
gcbench.py delegate to it; bigbuffers.py converts ru_maxrss bytes on darwin; buildext.py adds
-undefined dynamic_lookup. suite.py, workloads.py, gen_frag.py, bigcollect.py and compare.py are unchanged.
