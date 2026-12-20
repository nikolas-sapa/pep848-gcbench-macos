# PROJECT_STATE (final, 2026-12-20)

## Objective
Discover, validate, execute, write and prepare for publication a result with potential for an honest 10/10. Outcome: no 10/10 candidate; best candidate reclassified as lower-impact project and executed.

## Current phase
COMPLETE through staging. Awaiting explicit user approval for any outward-facing action.

## Selected candidate
C4-03 PEP 848 incremental GC (reclassified lower-impact project; 10/10 search = NO-GO).

## Current claim
On macOS/arm64 against fork-point main, PEP 848 incremental-gc (91b7749) under default thresholds shows 10.4x deque, 9.3x bigbuffers-200KB and 2.0x migrations peak RSS; cause is reclamation backlog; explicit full collections or lower thresholds (t0=200,t1=2) remove it on affected workloads; -X gc=legacy is not a main baseline.

## Gate status (selected project)
G0 pass | G1 pass | G2 pass | G3 partial | G4 pass | G5 pass | G6 partial | G7 pass | G8 pass | G9 partial | G10 fail (no independent human validation).

## Scores
Novelty 6.0, Impact 7.0, Refs 7.5, Technical 6.5, Reproducibility 8.0, Correctness 8.0, Citation 6.5. Raw = min = 6.0. Cap 8.5 (G10) not binding. Final 6.0/10. Classification B.

## Key decisions
D-001 five parallel scouts (66 candidates, 5 domains). D-002 NIST round-3 disputes shelved (clock ~2028). D-003 finalists C4-03, C1-01, C3-01 (+C4-02 alternate). D-004 red-team. D-005 reclassification. D-006 method (same-binary control, fork-point main, macOS shim).

## Deliverables
paper/paper.pdf (10 pp), paper/paper.tex, references.bib; SCORECARD.md; SUBMISSION_LOG.md; EXPERIMENTS/EXP-001..004.md; EXPERIMENT_PLAN.md; DECISION_LOG.md; results/headline_results.json; results/tables/compare_three.md; reproduction/reproduce.sh; docs/.
Staging copy: work/publish/pep848-gcbench-macos/ (and outputs/).

## Outstanding actions
- User approval before any public post, push, release or submission.
- Optional: Linux rerun; realapps tier; ask authors about later commits.

## Blockers
Gate 10 independent human validation not obtained.

## Round 2 (2026-12-20, after publication)
- Published round-1 result with user approval: https://github.com/nikolas-sapa/pep848-gcbench-macos , Pages https://nikolas-sapa.github.io/pep848-gcbench-macos/ , release v1.0.0 (verified live).
- Launched five fresh scouts (standards/regulatory; crypto/protocols; AI eval/scientific integrity; systems/PL; wildcard). 60 new dossiers (total 126 candidates).
- NEXT TARGET selected: S7-01 TRIKE near-codeword failure attack on submitted TRIKE-2 (ICCS NGCC round 1, June 2027 target). See NEXT_TARGET.md. Register: CANDIDATES_ROUND2.md.
- Runners-up: C9-01 C++26 contracts GCC conservative-IPA tax; W2-01 SAT 2027 LymphoSAT; C6-01 ONS TLFS; C6-02 Census 2030 DA.
