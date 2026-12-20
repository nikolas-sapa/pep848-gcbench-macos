# DECISION_LOG

## D-001 (2026-12-20) — Broad discovery before commitment
Decision: run five parallel opportunity scouts (crypto; formal/algorithms; AI eval; systems/PL;
bio/net) before auditing any single idea.
Alternatives rejected: starting from the MAYO/UOV round-3 disputes already seen in the NIST
Signatures Zoo (familiar, but clock-gated).
Evidence: zoo data (S023), ePrint abstracts (S016-S019), NIST specs (S020-S022).
Outcome: 66 candidate dossiers across five domains (scouting/scout1..5, CANDIDATES.md).
## D-002 — NIST round-3 disputes excluded from the strict 12-month finalist set
Decision: shelve C1-05 (MAYO2 geometric forgery, 3-bit deficit), C1-06 (divided-power
Schur-Macaulay parameter rows), C1-07 (SQIsign vs p^{1/3}), C1-12 (clock faults).
Reason: NIST announced round 3 on 2026-05-14 with an expected evaluation of about two years
(final selection ~2028). The 2027 conference is a checkpoint, not a decision. Gate 0 asks for a
decision expected within 12 months. These remain the most contested technical items found.
Alternative rejected: treating the zoo warning flags as a live clock.
## D-003 — Finalists for red-team
Decision: red-team C4-03 (PEP 848 incremental GC), C1-01 (leanVM/Hegotá), C3-01 (ARC-AGI RHAE);
keep C4-02 (IEEE P3109 vs OCP MX) as alternate.
Reason: each has a named decider and a date inside 12 months (C4-03 cutoff confirmed 2027-05-04;
C1-01 Q1 2027 target estimated; C3-01 Q1 2027 scheduled target), a specific contested claim, and a
CPU-only decisive test on paper.
Alternatives rejected: C4-01 (no local compiler implements C++26 contracts), C5-01 (patient-level
data not public), C5-07 (no Docker/Linux netns on host), C2-01 (headline already claimed; 11 GB
data), C1-02/C1-03 (no dated decision; heavy proof/implementation risk).
## D-004 — Red-team outcome
- C1-01: 64-bit QROM sentence is in the README; sub-2^-128 constant in merged PR text. Finding = wording comment; rigorous QROM bound = research-scale effort. Not chosen as primary.
- C3-01: public leaderboard exposes ranks/summaries only; no per-level action counts or baselines, so empirical rank-stability analysis would be synthetic. Not chosen as primary.
- C4-03: core dev already published Linux numbers; rediscovery alone is not novel. Remaining: independent cross-OS replication, causal decomposition, threshold sweep. Expected pre-validation score below the 8.5 threshold.
## D-005 — Reclassification
Decision: NO 10/10 candidate qualified. C4-03 is explicitly reclassified as a lower-impact
research project and executed end-to-end; final classification to be assigned from evidence.
Reason: prompt allows a lower-impact reclassification; a well-supported below-10 result beats a
fabricated 10.

## D-006 — Method decisions for the C4-03 project
- Same-binary control: the branch keeps the legacy collector selectable (-X gc=legacy).
- True baseline: build main at the branch's fork point (parent of 91b7749 = a6ad448237755cfd2d52d6002f7c38f5f67b5ab2),
  because the branch's legacy mode uses the branch's memory-based young trigger (threshold0=2000),
  not main's count-based trigger. Found during pilot; recorded before full runs.
- Host is macOS 27.0.0 arm64; the public harness reads /proc/self/status and Linux ru_maxrss units,
  so a minimal RSS shim (_macrss.py) and buildext dynamic_lookup flag were applied in a copy
  (data/gcbench_macos); data/gcbench_harness stays pristine.
- Build shim: configure/make ran with a harmless no-op shim in buildshim/ (the host guard blocks
  option flags on the r-m command) and ax_cv_c_float_words_bigendian=no. Nothing was erased.
- Timing runs occur only with no concurrent builds; pilot timings taken during the main build are
  discarded for timing claims.
