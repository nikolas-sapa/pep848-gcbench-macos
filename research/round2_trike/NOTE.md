# TRIKE near-codeword DFR: independent measurement on ICCS v1.6 parameters

Research note, 2026-12-20. Target S7-01. Status: measurements done for TRIKE-1, TRIKE-5, TRIKE-7, TRIKE-9; TRIKE-3 not measured (spec only, no implementation in v1.6 zip).

## Question
Does the near-codeword decoding-failure mechanism of ePrint 2026/2935 also hold for the current ICCS v1.6 TRIKE parameters, and how large is the DFR breach relative to the specification FLS model and the NIST-style targets?

## Method
- Sources: TRIKE ICCS v1.6 specification and implementation zip from pqc-trike.info (fetched 2026-12-20); ngcc-dev/ngcc-harness commit bbbebb0; ePrint 2026/2935 abstract and PKC Forum posts (2026-12-03, 2026-12-04).
- Probe: harness kem-36/reproduce_near_codeword_dfr.c adapted in one place for the v1.6 API (generate_error_vector takes a 16-byte salt; honest_error draws a random salt). All other code identical. v1.6 sources compiled unmodified.
- Bound: DFR >= sum_l zeta(l) * eps(l), zeta from Eq.1 of the paper (analytic overlap distribution, checked against 14,000 honest errors for TRIKE-1 and scaled counts for others), eps(l) from direct decoding probes with 95% Clopper-Pearson lower limits.
- Fixed seeds 10..23 per set; controls: full near codeword syndrome weight equals PARAM_D; honest kem_enc/kem_dec round trips; honest error vectors decode.

## Results (95% lower bounds)

| Set (ICCS v1.6) | Spec FLS model | Target | Paper claim (Annechini, PKC Forum 2026-12-03) | This measurement | Measured minus claimed | Above target | Expected failures in 2^80 decaps | Queries for one failure | Queries for ~2^13.2 failures |
|---|---|---|---|---|---|---|---|---|---|
| TRIKE-1 | 2^-174.40 | 2^-128 | 2^-53.72 | 2^-53.40 | +0.32 bits | +74.6 bits | 2^26.6 | 2^53.4 | 2^66.6 |
| TRIKE-5 | 2^-271.58 | 2^-256 | 2^-148.12 | 2^-129.15 | +18.97 bits | +126.8 bits | 2^-49.2 | 2^129.2 | 2^142.3 |
| TRIKE-7 | 2^-393.30 | 2^-384 | 2^-221.10 | 2^-221.83 | -0.73 bits | +162.2 bits | 2^-141.8 | 2^221.8 | 2^235.0 |
| TRIKE-9 | 2^-560.01 | 2^-512 | 2^-319.48 | 2^-323.84 | -4.36 bits | +188.2 bits | 2^-243.8 | 2^323.8 | 2^337.0 |

Control: submitted-set TRIKE-2 (old parameters) reproduced ngcc.dev kem-36-12 exactly with the unmodified harness: DFR >= 2^-74.8, expected failures in 2^80 >= 2^5.2.

## Interpretation
- All four implemented v1.6 sets have near-codeword DFR lower bounds far above both their targets and the specification FLS model estimates. TRIKE-1 is the only set for which the failure-based reaction attack fits the NGCC 2^80 chosen-ciphertext budget: our measured bound implies one failure per 2^53.4 decapsulations and 2^26.6 expected failures within 2^80, against the roughly 2^13 failures implied by the paper 2^66.9-query estimate.
- TRIKE-5/7/9 are not reachable within 2^80 queries via failures (even one failure needs 2^129 / 2^222 / 2^324 queries). They are non-compliant with their DFR targets but not broken within the NGCC budget by this attack.
- Agreement with the paper claims: TRIKE-1 +0.32 bits, TRIKE-7 -0.73 bits. TRIKE-5 is 19 bits stronger than the claimed bound (our direct measurement finds failures at overlaps 24-26 where the paper model appears more conservative). TRIKE-9 is 4.4 bits weaker (our overlaps 52-54; the paper estimate likely includes overlap 51 or an analytic eps).

## Caveats
- ePrint 2026/2935 full PDF was not accessible (Cloudflare; Wayback 403). The reaction-attack query model (F failures needed) was NOT independently re-derived; the 2^13.2 figure is implied by the paper claim 2^66.9 queries at claimed DFR 2^-53.72.
- TRIKE-3 not measured.
- Probe is a macOS arm64 build (Apple clang); ngcc.dev used Linux gcc. Counts are deterministic per seed and controls pass.

## Files
- results/v16_summary.json, results/v16_summary.md
- results/raw/exp102_v16_trike1_analysis.json, exp103_v16_trike{5,7,9}_analysis.json, probe txt files
- results/raw/trike_dfr_run.log (EXP-101 submitted TRIKE-2)
- src/exp102_v16_trike1.py, src/exp103_v16_sets.py, src/v16/reproduce_near_codeword_dfr_v16.c
