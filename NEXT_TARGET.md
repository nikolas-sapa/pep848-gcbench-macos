# NEXT_TARGET - round 2 selection (2026-12-20)

## Selected next target: S7-01 - TRIKE near-codeword failure attack on the submitted TRIKE-2

### Contested question (one sentence)
For the actually submitted TRIKE-2 parameter set, does failure-based static-key recovery need fewer than 2^80 decapsulations (the NGCC evaluation budget), as ePrint 2026/2935 claims at level 1, or about 2^88 queries as ngcc.dev estimates, and does the team promised revised decoder remove the near-codeword failure rate?

### Named deciding body and clock
Institute of Commercial Cryptography Standards (ICCS), NGCC public-key evaluation (China). ICCS notice 2026-09-20 states first-round evaluation is expected to be completed by June 2027. Target date, not a guaranteed ruling date; inside 12 months on the published plan.

### State of the dispute (primary sources fetched 2026-12-20)
- Annechini, Barenghi, Pelosi, A Key Recovery Attack on TRIKE Based on Decoding Failures, ePrint 2026/2935 (received 2026-11-18): near codewords give DFR above requirement for all parameter sets; level-1 attack uses fewer than 2^80 random ciphertexts and a 2^65.52 static-key-recovery step; toy validation with 2^29.50 queries.
- ngcc.dev finding kem-36-12 (2026-12-02): the paper figures are for a later specification revision with smaller blocks and no TRIKE-2. For submitted sets, measured 95% lower bounds: TRIKE-2 2^-74.8 (stated 2^-128), TRIKE-5 2^-128.0 (stated 2^-256), TRIKE-7 2^-222.6 (stated 2^-384), TRIKE-9 2^-269.0 (stated 2^-512). At 2^80 queries about 2^5 failures are expected for TRIKE-2; the query count for submitted TRIKE-2 recovery has NOT been computed; the paper 2^13-failure estimate would need about 2^88 queries. Classified High, not Critical. Reproducer: NGCC_LONG=1 sh kem-36/reproduce_near_codeword_dfr.sh.
- TRIKE team PKC Forum reply (2026-12-04): acknowledges near codewords raise DFR above bounds assumed in the IND-CCA analysis; plans decoder optimization plus revised DFR and parameter analysis.
- Harness: github.com/ngcc-dev/ngcc-harness HEAD bbbebb09a38d7a28e0d277d1c65594074a51e7d3, public, includes candidate reference sources and kem-36 reproducers.

### Why this could be 10/10
- Fresh (Dec 2026) two-sided quantitative dispute about whether a live standardization candidate is broken within the official 2^80 budget.
- Decisive CPU result: an independent computation of the failure-based recovery query complexity for the submitted TRIKE-2 (and the other submitted sets) from measured overlap distribution and failure rates, with toy-scale end-to-end validation; determines whether TRIKE-2 is below or above 2^80.
- Named decider with dated target (ICCS, June 2027); public harness; cites across code-based cryptography, PQC standardization (QC-MDPC: BIKE/HQC lineage), decoding-failure cryptanalysis, and evaluation methodology.

### Gate assessment (pre-execution)
G0 pass (official target June 2027; target not guaranteed) | G1 pass | G2 pass | G3 uncertain (no independent submitted-parameter computation found; ngcc.dev may compute it) | G4 pass (CPU-only, public harness) | G5 not tested | G6 not tested | G7 not tested | G8 partial | G9 pass | G10 not tested.

### Preregistered experiment sketch (to finalize before running)
EXP-101: clone ngcc-harness at bbbebb09; build kem-36; run near-codeword reproducer; confirm measured eps(l), zeta(l) and DFR bounds. Acceptance: reproduces ngcc.dev lower bounds within reported precision.
EXP-102: implement the paper failure-based recovery model for submitted parameters; compute expected failures at 2^80 queries and the query count needed to reach the recovery threshold; compare with 2^88 estimate and 2^80 budget. Toy validation at scaled parameters.
EXP-103: if a revised TRIKE decoder/parameters appear, recompute near-codeword DFR under the revision.

### Main risks / what would make it not 10/10
- ngcc.dev or authors publish the submitted-parameter query count first.
- Team revision replaces the submitted set before June 2027.
- ICCS process opaque; target date may slip.
- Modeling the recovery threshold may require assumptions from the paper that cannot be verified without its full text (ePrint PDF blocked via curl; try Wayback or authors version).
- If result is only a re-derivation of the ~2^88 estimate, it is a comment-level correction, not a 10/10.

### Runners-up (audited at dossier level, not selected)
- C9-01 C++26 contracts GCC 16.2 conservative-IPA tax: hard ballot clock (~Feb 2027) but GCC 16.2 not installed locally and x86 provisioning needed; 47% figure is not a contracts delta.
- W2-01 SAT Competition 2027 LymphoSAT AI-track generalization: rules decision 2027-01-29, but public solver bundle not found on SAT 2026 downloads page.
- C6-01 ONS TLFS transition: confirmed July 2027 Board decision, but microdata access/licence unverified and ONS may publish equivalent diagnostics.
- C6-02 Census 2030 disclosure avoidance: mid-2027 demo confirmed, final DSEP selection 2027-2028 estimated; no confidential microdata.
- S7-02 Ethereum PQ Orbit, S7-03 BBRv3, W2-03 PostgreSQL 20 prefetch: weaker clock or open design question.
