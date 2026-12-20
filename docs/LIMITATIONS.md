# Limitations and non-claims

- Host: one machine (Apple Silicon arm64, macOS 27.0.0, 8 cores, 16 GB). No Linux/x86 rerun;
  Wouters Linux numbers are cited, not independently reproduced here.
- Harness port: RSS is read via Mach task_info instead of /proc; the extension is built with
  dynamic_lookup. Core benchmark code paths are unchanged.
- gcbench pathology tests are stress tests that exaggerate GC effects relative to real programs;
  real-application tier (pyperformance, Sphinx docs build) was not run.
- Branch snapshot: incremental-gc at 91b7749 (2026-12-20). Later commits may change behavior.
- Baseline: main at fork point a6ad448 built with the same configure/make flags (no PGO).
- No causal claim beyond the measurements: mechanism evidence is interventional (periodic collect,
  gc.disable) on one workload family.
- Non-claim: this does not show PEP 848 should be rejected; it quantifies a tradeoff and one mitigation.
- Non-claim: does not estimate frequency of these patterns in real applications.
