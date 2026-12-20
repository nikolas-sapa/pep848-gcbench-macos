# SCORECARD

Project: C4-03 PEP 848 incremental GC replication (reclassified lower-impact project)
Assessment date: 2026-12-20

## Scores (conservative anchors)

| Dimension | Score | Evidence | Remaining gap |
|---|---|---|---|
| Novelty | 6.0 | First independent macOS/arm64 replication against fork-point main; mechanism isolation; threshold sweep; -X gc=legacy caveat. Regressions themselves already public in Wouters post (2026-10-16). | No new algorithm or proof; core phenomenon already known. |
| Impact | 7.0 | Decision clock: Python Steering Council / core team on PEP 848 before 3.16 beta1 2027-05-04 (PEP 826). Actionable: defaults/adaptive trigger/legacy baseline warning. | Deciding body already aware of regressions; uptake uncertain. |
| References and priority | 7.5 | PEP 848, PEP 826, Wouters post, Shannon reply, gcbench harness and README, branch source and docs, cited prior reverts; 28-entry source ledger. | Not a full GC literature review. |
| Technical contribution | 6.5 | Preregistered 3x3-run pathology matrix (16 benchmarks), interventional mechanism experiments (periodic collect, gc.disable, final collect), threshold sweep with Pareto configs, negative control json_churn. | Measurement study, not theory or new mechanism. |
| Reproducibility | 8.0 | Pinned commits, SHA-256 harness checksums, environment lock, one-command script, raw JSONL preserved. | Script assembled from executed steps; not rerun end-to-end from a clean host by an unfamiliar user; macOS RSS shim. |
| Correctness | 8.0 | Criteria met 3/3; tight ranges (e.g. deque peak 2868-2874 MB; periodic 20k 242.5-242.7 MB); main baseline reproduces Wouters base numbers (277 vs 241 MB, 232 vs 206 MB); negative control indistinguishable. | One host; exploratory sweep rows single-run or 3-run only; no Linux rerun. |
| Citation potential | 6.5 | CPython runtime/GC researchers; Python performance/operations; benchmark methodology. | Modest breadth; a technical note, not a field-shaping result. |

Raw overall score = minimum dimension = 6.0
Automatic caps: no independent validation -> max 8.5 (not binding). Gate 0 passes (not capped). Executed experiment beyond arithmetic. Not a cost-model margin. Multiple audiences. No other caps.
Final honest overall score = 6.0 / 10

## Gate scorecard

| Gate | Status | Evidence |
|---|---|---|
| G0 Live decision clock | pass | Python Steering Council / CPython core team, PEP 848 decision before 3.16.0 beta1 2027-05-04 (PEP 826, confirmed schedule). |
| G1 Contested claim | pass | PEP 848 claims vs Wouters 2026-10-16 regressions; Shannon reply a bit worrying. |
| G2 Decision-changing result | pass | Quantified tradeoff, mechanism, Pareto threshold configs, legacy-option caveat. |
| G3 Verified novelty | partial | Regressions public; replication/mechanism/sweep new; incremental not breakthrough. |
| G4 Feasibility | pass | CPU-only, ~1 h on 8-core/16 GB; Modal spend $0. |
| G5 Correctness | pass | Preregistered numeric criteria met; 3 repeats; controls; raw data. |
| G6 Reproducible artifact | partial | Pinned, checksummed, scripted; clean-host end-to-end rerun not performed. |
| G7 Research integrity | pass | Limitations, non-claims, negative results, AI disclosure, raw evidence preserved. |
| G8 References and priority | pass | Primary sources read; source ledger; novelty map. |
| G9 Citation surface | partial | Three to four plausible communities, modest breadth. |
| G10 Independent validation | fail | No human reviewer or external reproduction. AI subagents are not independent validation. |

## Independent validation
obtained: false. No external human or group has checked the results.

## Negative results preserved
- Under the preregistered criterion no single-knob threshold setting achieved peak RSS < 1.5x main AND longest pause < main on both workloads; only exploratory combinations did.
- gc.disable() peak (2484.8 MB at 400k) is not higher than automatic incremental (2552.3 MB at 400k): automatic incremental collections barely help.
- Hypothesis sub-prediction that RSS would drop toward baseline after final collect failed (only 15-55 MB of ~2.8 GB freed): allocator retains but reuses memory.
- Larger thresholds worsen memory (t1=20: 3586 MB; t0=8000: 2577 MB, 595 ms pause); t1=40,t0=8000 produced zero collections in-run.

## What would move the score higher
- Independent human reproduction on Linux and macOS (Gate 10).
- Run realapps tier (pyperformance subset, Sphinx docs build) and web_service 4t/8t.
- Test tuned thresholds on realistic workloads to show no throughput downside.
- Confirm with authors whether a later branch commit changes the trigger.

## Final classification
B. STRONG RESEARCH RESULT - BELOW 10/10. Honest overall 6.0/10; 10/10 candidate: none (NO-GO for the 10/10 objective).
