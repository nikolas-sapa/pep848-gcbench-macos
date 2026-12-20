# Scout 10: Wildcard. Math/combinatorics/algorithms, formal verification, bio challenges, forecasting, physics, open-source correctness/security

Scouting date: 2026-12-20 UTC. Work dir: `/Users/nikolassapalidis/Documents/Codex/2026-12-20/new-chat-2/work/research/2026-12-20-live-clock/scouting/round2/`.

Constraint: solo independent researcher, CPU-only (8 cores, 16 GB RAM, no GPU, <= $20 cloud), weeks not months.

Verification rule: primary pages, APIs and PDFs fetched 2026-12-20 unless marked indexed-only or secondary. `confirmed` means a primary source states the date or clock. `estimated` means inferred or explicitly provisional. `unverified` means not checked against a primary source. No claim below predicts the outcome of a deciding body.

Gates (same working definitions as scout5):
- G0: domain fit + concrete contested or unverified quantitative claim.
- G1: named deciding body + decision expected by 2027-12-20 with primary-source clock.
- G2: CPU-only decisive test fits 8 cores/16 GB/<= ~60 CPU-hours/<= $20.
- G3: public data sufficient, or realistically obtainable without wet lab/GPU.
- G4: distinct new result with >= 3 plausible citing communities and no obvious scoop.

## Top 3 strongest candidates

1. **W2-01 SAT Competition 2027, LLM-generated solver generalization.** Organizers themselves state the real challenge is generalization beyond the training database. LymphoSAT's AI-track win (PAR-2 2813.50, 146 solved) is fresh, public and quantifiable. SAT 2027 dates are hard (proposal notification 2027-01-29; conference 2027-07-05 to 07-09). CPU-only stratified re-evaluation fits budget. Strongest rejection: 2027 competition and AI rules are not yet approved, and organizers have already disclosed the memorization concern.
2. **W2-03 PostgreSQL 20 index prefetching, headline speedup vs relevant baseline.** Hard release clock (final commitfest 2027-03-01 to 03-31; PostgreSQL 20 planned 2027-09). Patch v43 is public and still uncommitted after 3.5 years. Authors' own slides show the 32.9x headline uses stock PG19 plain-index scan (8.70 s), while PG19 bitmap scan is already 0.378 s and patched plain scan is 0.275 s, about 1.37x over the plan actually chosen. Strongest rejection: hardware-dependent benchmark with many author-run variants; merge could slip again.
3. **W2-02 DESI DR3 dark-energy preference.** Named collaboration, public DR2 likelihood data, explicit 2.8-4.2 sigma claim, first full five-year results expected 2027. Strongest rejection: no exact DR3 date, DR2 is already heavily reanalyzed, and independent CPU work may not be decisive for DR3.

Honourable mentions / near misses: **W2-04 OpenSSL CVE-2026-121481 severity** has the sharpest contested number (OpenSSL Low vs CISA-ADP 5.9 Medium; some derived advisories indexed at Critical 9.8) but no scheduled decider. **W2-05 Prediction Tournament** has excellent dated rounds but no public wrong claim yet. **W2-06 CASP17 multimer** is fresh and CPU-auditable but the assessment conference already happened 2026-12-01 to 12-04.

## Shortlist

| ID | Working title | Deciding body | Clock | Confidence |
|---|---|---|---|---|
| W2-01 | SAT 2027: LLM-generated solvers, generalization vs family recognition | SAT 2027 organizers / Steering Committee | proposals 2027-01-08; notification 2027-01-29; event 2027-07-05 to 09 | confirmed for conference; estimated for competition approval |
| W2-02 | DESI DR3: dynamical dark energy vs LambdaCDM | DESI collaboration | first full 5-year results expected 2027 | estimated |
| W2-03 | PostgreSQL 20 index prefetching: 32.9x or 1.37x? | PostgreSQL committers | final CF 2027-03-01 to 03-31; release planned 2027-09 | confirmed |
| W2-04 | OpenSSL CVE-2026-121481: Low vs Medium/Critical | OpenSSL security team / NVD / CISA ADP (no scheduled review) | none located | unverified for any future action |
| W2-05 | Prediction Tournament: forecasting social-science RCTs | The Agency Fund + academic partners | submission 2027-03; rounds May/Aug/Nov 2027 | provisional dates confirmed on site |
| W2-06 | CASP17 multimer ranking and agentic stoichiometry | CASP17 assessors / Proteins special issue | results live 2026-11-29; papers expected 2027 | estimated for papers |
| W2-07 | CAMI III longitudinal gut strain recovery | CAMI III organizers/assessors | submissions close 2027-01-31 | confirmed deadline |
| W2-08 | Flucasting 2026/27: human crowd vs statistical flu forecasts | Metaculus + UVA Biocomplexity Institute | deadline 2027-06-01 | confirmed cutoff (indexed); scoring date estimated |
| W2-09 | DREAM Cell Map Challenge generalization | DREAM Challenges + CM4AI/AnVIL | final testing ends 2027-02-01 | confirmed cutoff (indexed); results estimated |
| W2-10 | Alpoge-Anonymous-Claude 41 Lean proofs: kernel pass vs semantic fidelity | no single body; community review / Formal Conjectures maintainers | none dated | speculative |
| W2-11 | Lean kernel soundness bug 17202 | Lean FRO kernel maintainers | already fixed/closed 2026-12-15 | resolved, fails opportunity test |
| W2-12 | Linux kernel CVE surge: actionable signal or inflated count? | Linux kernel CVE team / TAB | none located | unverified |

---


## W2-01: SAT Competition 2027, LLM-generated solver generalization

- **candidate_id:** W2-01
- **domain:** computational logic / SAT solving / AI-for-algorithms / benchmark integrity
- **working_title:** Does LymphoSAT AI-track win demonstrate general LLM-generated SAT capability, or mostly recognition of benchmark families present in its training database?
- **contested_question:** Does the 2026 AI-track winning score (PAR-2 2813.50, 146 solved) survive held-out-family evaluation against generic Kissat/satsuma baselines, or does it collapse when structurally similar training families are removed?
- **current_belief_or_dispute:** SAT Competition 2026 slides (Fazekas, Heule, Iser, 2026-07-23) report AI-track winner Lymphosat at PAR-2 2813.50 with 146 solved, and list main-track winner satsuma-iter+ae-kissat-mab at PAR-2 3430.95 with 136 solved. Slides say Lymphosat uses over 100 family-specific LLM-generated solvers, mostly specialized preprocessing including proofs. Organizers explicitly ask whether instance data acts as long-term memory and call measuring generalization beyond the training database the real challenge, not just memorization. Possible mitigation is avoiding structurally similar instances in the AI track. The 2026 site also records that two solvers omitted at intake changed third place after reinstatement, and that benchmark selection was made deterministic only on 2026-07-15. Thus both the score and evaluation protocol are live issues.
- **named_deciding_body:** SAT 2027 Organizing Committee, Workshop Chairs, Program Chairs and Steering Committee; SAT Competition 2027 organizers if the affiliated competition is approved.
- **decision:** approval and rules of SAT 2027 workshops/competitions, especially AI-generated/AI-tuned subtrack eligibility, benchmark reuse and structural-similarity exclusions; competition rankings at SAT 2027.
- **decision_date:** proposal submission 2027-01-08; notification of decisions 2027-01-29; SAT 2027 Barcelona 2027-07-05 to 07-09 (workshops 07-05/06, main conference 07-07 to 09). Exact SAT Competition 2027 rules and deadlines not yet published.
- **date_confidence:** confirmed for SAT 2027 conference and proposal dates; estimated for competition approval and competition dates.
- **decision_clock_primary_source:** SAT 2027, Barcelona, July 5-9, 2027. URL https://satisfiability.org/SAT27/ accessed 2026-12-20. Evidence: conference takes place July 5-9, 2027; workshop and competition proposals due January 8, 2027.
- **primary_sources_read:**
  - SAT-2027 Affiliated Events, Call for Workshop and Competition Proposals. URL http://satisfiability.org/SAT27/pages/affiliated-events.html accessed 2026-12-20. Establishes proposal submission 2027-01-08, notification 2027-01-29, workshops July 5-6 and main conference July 7-9, 2027; reviewed by Workshop Chairs, Program Chairs and Steering Committee.
  - SAT Competition 2026 organizers slides. URL https://satcompetition.github.io/2026/downloads/satcomp26slides.pdf dated 2026-07-23. Establishes Lymphosat AI 2813.50 PAR-2, 146 solved; over 100 family-specific LLM-generated solvers; organizers generalization/memorization discussion. PDF fetched and text extracted.
  - SAT Competition 2026 news. URL https://satcompetition.github.io/2026/ accessed 2026-12-20. Establishes two solvers omitted at intake reinstated 2026-08-10, changing third place; deterministic benchmark selection uploaded 2026-07-15; sources available.
- **closest_existing_work:** SAT Competition 2026 AI-generated/AI-tuned subtrack; LymphoSAT paper and proceedings; LLM-for-SAT and algorithm-selection literature; benchmark contamination and data-leakage studies in ML. No independent held-out-family audit located.
- **priority_and_novelty_assessment:** High priority, high novelty. Result is four months old, organizers name the unresolved question, and a quantitative decomposition before the January rules decision and July competition could be cited by organizers and AI-for-math groups.
- **proposed_new_result:** Obtain public Lymphosat solver bundle or documented subset; evaluate on GBD-tagged SAT 2026 instances and, after release, SAT 2027 benchmarks. Pre-register a stratified sample crossing family and difficulty. Compare Lymphosat, generic fallback Kissat, satsuma main winner and a simple family-recognition oracle. Report PAR-2, solved counts, and fraction of gain attributable to specialized preprocessing/proofs versus family selection. Run leave-one-family-out grouping.
- **decision_changed:** Whether SAT 2027 retains benchmark families similar to training data in AI subtrack, requires held-out-family splits, or renames award as specialized-solver track rather than general SAT capability result.
- **data_and_inputs:** SAT Competition 2026 GBD tagged instances and URI file; public solver sources; slides and detailed instance-wise results; LymphoSAT paper; SAT 2027 benchmark release later. Solver bundle availability must be checked before starting.
- **cpu_feasibility:** High for stratified audit. Full 100+ solver ensemble x full benchmark is too large for 60 CPU-hours; pre-registered subset (for example 20 to 40 instances x selected solvers, capped runs) fits. Disk and RAM modest for sequential solvers.
- **estimated_cpu_hours:** 30-60 for subset. Full AI track likely hundreds to thousands of CPU-hours, out of budget.
- **main_risks:** SAT Competition 2027 may not yet be approved or may change AI track rules on 2027-01-29; solver sources may be incomplete or slow to build; subset selection can be accused of cherry-picking; organizers already disclosed concern, lowering novelty; authors may publish their own ablation first.
- **falsification_tests:** If Lymphosat retains at least 90% of PAR-2 advantage over generic baselines on families excluded from its solver-generation data, and fallback Kissat is not main driver, generalization claim supported. If most solved instances lie in recognized training families, or gain vanishes on held-out families, family-recognition explanation confirmed. If subset cannot reproduce full-ranking order at all, downgrade to protocol critique only.
- **plausible_citing_communities:** SAT solver developers and formal verification; AI-for-mathematics/agentic program synthesis; benchmark contamination and evaluation researchers; automated reasoning competition organizers.
- **gate_status:** G0 pass; G1 pass (proposal decision confirmed; competition estimated); G2 pass for subset; G3 pass subject to solver availability; G4 pass.
- **kill_or_shelve_reason:** Kill if competition proposal rejected on 2027-01-29 or Lymphosat sources/bundle unavailable. Otherwise strong.
- **next_action:** Check public solver download and LymphoSAT paper for release; draft held-out-family protocol with numeric thresholds; publish before 2027-01-29 if aiming at rules, otherwise before July 2027.

---

## W2-02: DESI DR3, dynamical dark energy vs LambdaCDM

- **candidate_id:** W2-02
- **domain:** observational cosmology / dark energy / public-data statistics
- **working_title:** Does the DESI preference for evolving dark energy survive independent likelihood and supernova-calibration stress tests and persist in DR3?
- **contested_question:** Is the reported 2.8-4.2 sigma preference for w0waCDM over flat LambdaCDM a robust cosmological signal, or a compilation-dependent result driven by supernova calibration and prior choices?
- **current_belief_or_dispute:** DESI DR2 Results II abstract (arXiv:2503.14738) reports BAO from more than 14 million galaxies and quasars over three years. BAO alone prefers parameters in mild 2.3 sigma tension with CMB. Adding CMB gives 3.1 sigma preference for w0wa over LambdaCDM, in quadrant w0 > -1, wa < 0. Including supernovae gives 2.8-4.2 sigma depending on SNe sample. DESI homepage states that as of 2026-04-15 it completed observations for its originally planned five-year survey, observed more than 47 million galaxies and quasars, and is continuing. Berkeley Lab announcement of 2026-04-15 says first dark-energy results from full five-year survey expected in 2027. Dispute: whether evolving-DE preference is real or analysis-dependent; many independent reanalyses already exist.
- **named_deciding_body:** DESI collaboration (Data Release 3 and associated cosmology papers), with community replication.
- **decision:** public DR3 BAO and full-shape cosmological constraints; whether collaboration reports persistence, weakening or resolution of w0wa preference.
- **decision_date:** 2027 for first full five-year results (expected); exact date not announced. DR3 public release timing not verified.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** DESI completes planned 3D map of the universe and continues exploring, LBL newscenter URL https://newscenter.lbl.gov/2026/04/15/desi-completes-planned-3d-map-of-the-universe-and-continues-exploring/ dated 2026-04-15. First dark-energy results from full five-year survey expected in 2027. Page indexed in search; direct fetch returned 403/Cloudflare. Official DESI home independently confirms 2026-04-15 five-year milestone.
- **primary_sources_read:**
  - DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints. URL https://arxiv.org/abs/2503.14738, abstract fetched 2026-12-20 via export.arxiv.org. Establishes 3.1 sigma with BAO+CMB; 2.8-4.2 sigma including SNe depending on sample; 2.3 sigma BAO-CMB tension under flat LambdaCDM.
  - DESI official home page. URL https://www.desi.lbl.gov/ fetched 2026-12-20, news item dated 2026-04-15. Establishes planned five-year survey completed, more than 47 million galaxies and quasars observed, survey continuing.
  - DESI Data releases documentation. URL https://data.desi.lbl.gov/doc/releases/ fetched 2026-12-20. DR1 released 2025-03-19 and EDR 2023-06-13 listed public; DR3 not listed. Public DR2 directory returned HTTP 401 on direct probe, so access may require registration.
- **closest_existing_work:** DESI DR1 and DR2 cosmology series; Planck and supernova likelihood analyses; many independent w0waCDM reanalyses and critiques already public. No decisive independent DR3 replication can exist before DR3 data.
- **priority_and_novelty_assessment:** High impact, medium-low novelty for DR2 reanalysis, high novelty only when DR3 arrives. A pre-registered portable likelihood-audit pipeline could produce a fast independent number within days of DR3, but competition is crowded.
- **proposed_new_result:** Pre-register independent pipeline on public DR2 summaries: vary SNe compilations and calibration, BAO likelihood approximations, CMB priors and w0wa parametrization; quantify how each choice moves sigma preference. Build DR3 ingestion harness that reproduces published BAO likelihoods and reports model-comparison table immediately on release.
- **decision_changed:** Whether community treats preference as robust evidence for new physics or supernova-dependent; may inform DESI framing and independent cosmological-model papers.
- **data_and_inputs:** DESI DR1/DR2 BAO and clustering likelihoods, Planck CMB likelihood, public Pantheon+/DES-SN5YR/Union compilations, public analysis software. DR3 not yet available.
- **cpu_feasibility:** High for BAO/SN+CMB summary likelihood MCMC, tens of CPU-hours. Full-shape perturbation-theory reanalysis may exceed 16 GB RAM and 60 CPU-hours. Cloud x86 CPU within $20 plausible for summary-level only.
- **estimated_cpu_hours:** 20-60 summary-level; much higher for full-shape.
- **main_risks:** DR3 may slip past 2027 or be embargoed; public DR2 access not confirmed on direct probe; hundreds of papers already dissect DR2; decisive evidence is new data, not more reanalysis; no formal vote, so decision is publication.
- **falsification_tests:** If DR3 BAO+CMB weakens below 3 sigma or shifts parameters toward LambdaCDM, dynamical-DE claim loses support. If independent reanalyses across at least 3 SNe compilations give consistent >= 3 sigma and DR3 confirms, robustness objection weakens. If our pipeline cannot reproduce published DR2 sigma within 0.2 sigma, it is not ready for DR3.
- **plausible_citing_communities:** observational cosmologists; dark-energy model builders; BAO/SN survey statisticians; science communicators and physics meta-research.
- **gate_status:** G0 pass; G1 pass only at estimated 2027 level; G2 pass for summary-level; G3 uncertain until DR2/DR3 access verified; G4 pass impact, weak novelty.
- **kill_or_shelve_reason:** Shelve as DR2 reanalysis unless distinct pre-registered pipeline ready before DR3. Kill if DR3 moves beyond 2027 or data access requires collaboration membership.
- **next_action:** Verify data.desi.lbl.gov DR2 access after registration; confirm LBL announcement directly in browser; pre-register exact DR3 audit before release.

---

## W2-03: PostgreSQL 20 index prefetching, 32.9x headline vs relevant baseline

- **candidate_id:** W2-03
- **domain:** database systems / open-source maintainer decision / performance correctness
- **working_title:** Do index-prefetching speedups of 2.6x to 32.9x hold against the plan PostgreSQL actually chooses, and under cached or default-concurrency workloads?
- **contested_question:** Is the index-prefetching patch a broad 32.9x win, or is that ratio an artifact of comparing against an uncached plain index scan the planner avoids, with only about 1.37x over relevant bitmap-scan baseline and no gain when cached?
- **current_belief_or_dispute:** Peter Geoghegan Speaker Deck overview (indexed 2026-10-03) reports local NVMe SSD, no client overhead, effective_io_concurrency of 100 (quite high for production), about one million rows. PG19 versus patch: sequential forward 318 ms to 122 ms (2.6x); backwards 6.88 s to 0.24 s (28.5x); randomized 8.70 s to 0.26 s (32.9x). Same slides give randomized test: fully cached PG19 plain index scan 124.725 ms and master+prefetch 125 ms, essentially no gain; fully cached bitmap scan 256.244 ms. Completely uncached: PG19 plain index scan 8590.408 ms, PG19 bitmap scan 377.832 ms, master+prefetch 275 ms. Headline 32.9x uses stock plain-index scan as denominator, while planner always picks bitmap scan in practice and patched plain scan beats bitmap by about 1.37x. Patch still uncommitted: CommitFest ID 4351, created 2023-06-08, version v43 with 9 patches (+3643/-922 all patches) last modified 2026-12-01, latest email 2026-12-18, status PG20-4 Needs review, moved between commitfests 19 times. Recent revisions include WIP AIO race and IO-wait fixes.
- **named_deciding_body:** PostgreSQL committers, via pgsql-hackers review and CommitFest.
- **decision:** commit index-prefetching patch set (and planner costing changes) to PostgreSQL 20, or defer/reject.
- **decision_date:** PG20-4 runs 2027-01-01 to 2027-01-31; PG20-Final open for submission 2027-01-01 to 2027-02-28, runs 2027-03-01 to 2027-03-31; PostgreSQL 20 planned for September 2027.
- **date_confidence:** confirmed.
- **decision_clock_primary_source:** PostgreSQL Developer Roadmap, URL https://www.postgresql.org/developer/roadmap/ fetched 2026-12-20. Next major release is PostgreSQL 20, planned for September 2027. CommitFest home independently gives PG20-Final dates.
- **primary_sources_read:**
  - CommitFest patch 4351 Index Prefetching. URL https://commitfest.postgresql.org/patch/4351/ fetched 2026-12-20; latest email 2026-12-18. Establishes v43, 9 patches, +3643/-922, open since 2023-06-08, repeatedly moved, currently Needs review in PG20-4 (2027-01-01 to 01-31); includes WIP race-condition fixes.
  - CommitFest home schedule. URL https://commitfest.postgresql.org/ fetched 2026-12-20. Establishes PG20-4 2027-01-01 to 01-31; PG20-Final 2027-03-01 to 03-31; drafts until 2027-02-28.
  - Peter Geoghegan, An Overview of Index Prefetching, Speaker Deck. URL https://speakerdeck.com/peterg/an-overview-of-index-prefetching indexed 2026-10-03; fetched 2026-12-20. Establishes all speedup and baseline numbers above, including fully cached and uncached plain vs bitmap comparisons, local NVMe, eic=100.
- **closest_existing_work:** pgsql-hackers thread and 43 patch versions; PG19 asynchronous I/O infrastructure and bitmap prefetching; author benchmarks and CFBot results. No independent third-party benchmark with pre-registered relevant-baseline decomposition located.
- **priority_and_novelty_assessment:** High priority, high novelty for independent benchmark audit. Patch has direct correctness and performance consequences for major database, and final commit window is fixed. Clean decomposition before March 2027 can be cited in thread.
- **proposed_new_result:** Rent Linux x86 instance with local NVMe. Build stock PG19, master, and patched v43 from public sources. Pre-register workload: generated tables around 78k heap pages per range query; sequential forward/backward/randomized scans; cold and warm cache; effective_io_concurrency 1, 10, 100; shared_buffers varied; concurrency 1 and 8. Measure latency and buffers/IO. Compute ratios against three baselines: stock plain scan, stock bitmap scan, patched bitmap. Identify whether planner selects prefetched plain scan under default settings and whether cached throughput regresses. Publish scripts and raw results.
- **decision_changed:** Whether committers accept headline speedups as justification for planner costing changes, or require narrower claims and regression guards before PG20.
- **data_and_inputs:** Public git master and patch v43 from CommitFest; PG19 source; generated test data; slides and mailing-list numbers. No proprietary data.
- **cpu_feasibility:** Medium-high. Runtime I/O-bound and wall-clock matters, but 8 vCPU/16 GB local-NVMe cloud instance for roughly 15-25 hours is within $20 on spot/on-demand low-cost providers. CPU-hours 20-50. Apple Silicon local run weaker because claim is Linux NVMe.
- **estimated_cpu_hours:** 25-50.
- **main_risks:** Results depend on SSD, filesystem, kernel, cache state, table layout and eic; patch changes weekly, v43 may be superseded; author may publish rebuttal benchmark; benchmark tuning disputes; decision is subjective merge, not numeric vote; patch may be deferred again.
- **falsification_tests:** Claim robust if patched plain scan beats best competing bitmap by at least 2x across mixed cold/warm workloads at default eic and no >= 5% regression on cached or short-LIMIT queries. Claim overstated if gain over bitmap is below 1.5x, vanishes when cached or at default eic, or planner does not choose patched scan without changing cost constants.
- **plausible_citing_communities:** PostgreSQL core and extension developers; database storage/access-path researchers; Linux AIO and NVMe performance engineers; open-source benchmark and reproducibility groups.
- **gate_status:** G0 pass; G1 pass; G2 pass with cloud NVMe caveat; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Do not kill unless v43 sources fail to build or later revision already lands in master. Even if committed, post-commit benchmark useful but less decision-relevant.
- **next_action:** Snapshot v43 patch set and commit hash immediately; pre-register baseline decomposition and regression thresholds; run on Linux NVMe before 2027-03-01 and post to pgsql-hackers.

---

## W2-04: OpenSSL CVE-2026-121481, Low vs Medium/Critical severity

- **candidate_id:** W2-04
- **domain:** applied cryptography / vulnerability scoring / open-source security
- **working_title:** Is CVE-2026-121481 a critical remotely reachable OpenSSL overflow or a Low-severity caller-misuse bug?
- **contested_question:** Can an attacker trigger the EVP_EncodeBlock integer-overflow heap write in real deployments, justifying Medium or Critical network scores, or is reachability restricted to callers that already hold an approximately 2 GB buffer and pass a near-INT_MAX length?
- **current_belief_or_dispute:** Official CVE record CVE-2026-121481, published 2026-11-18, updated 2026-11-30. OpenSSL CNA metric: Low. CISA ADP Vulnrichment: CVSS 3.1 5.9 Medium, AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:N/A:H; SSVC Exploitation none, Automatable no, Technical Impact partial. OpenSSL description: EVP_EncodeBlock base64-encodes caller-supplied length; for lengths near INT_MAX, encoded-size arithmetic overflows signed int and writes past caller-allocated output. No attacker-triggered path identified; TLS, QUIC and CMS never encode such buffers; CLI cannot practically be made to; caller must supply attacker-controlled length and already hold about 2 GB. Fix reference OpenSSL PR 33652. Some redistributor/GitHub advisory mirrors indexed at Critical 9.8 with network/low-complexity vector; that score was not confirmed in live CVE record and may be stale. Sharpest verified conflict is OpenSSL Low vs CISA-ADP 5.9 Medium.
- **named_deciding_body:** OpenSSL security team (CNA), NVD analysts and CISA ADP; no scheduled review or appeal clock located.
- **decision:** final severity score and any correction to advisory or CVE record.
- **decision_date:** none located. Record already updated 2026-11-30. No dated future action found.
- **date_confidence:** unverified.
- **decision_clock_primary_source:** none. CVE record fetched via https://cveawg.mitre.org/api/cve/CVE-2026-121481.
- **primary_sources_read:**
  - CVE Program CVE record API for CVE-2026-121481. URL https://cveawg.mitre.org/api/cve/CVE-2026-121481 fetched 2026-12-20; published 2026-11-18, updated 2026-11-30. Establishes OpenSSL CNA Low; CISA-ADP CVSS 5.9 Medium; SSVC values; full technical description; PR 33652 reference.
  - OpenSSL vulnerabilities index. URL https://openssl-library.org/news/vulnerabilities/ HTTP 200 on probe. Official advisory index; specific advisory page not extracted.
- **closest_existing_work:** OpenSSL advisory and patch; CISA Vulnrichment; NVD record; security commentary on AI-era CVE volume and OpenSSL review of many 2026 CVEs. No public caller census quantifying reachable applications located.
- **priority_and_novelty_assessment:** Medium priority, medium novelty. Claim crisp and policy-relevant, but vendor fix shipped and no decider scheduled. Caller census could influence NVD/CISA or distro urgency, not reverse bug.
- **proposed_new_result:** Build local harness confirming trigger conditions and minimum allocation/length. Instrument EVP_EncodeBlock and scan public Debian/Fedora source packages for call sites where length is non-constant and plausibly attacker-controlled near INT_MAX. Report count of reachable callers and affected packages. Deliver exposure matrix by argument provenance.
- **decision_changed:** Whether distros treat score as network-critical for emergency patching, or as Low with normal cadence; may inform NVD/CISA rescoring.
- **data_and_inputs:** Public CVE record, OpenSSL source and PR 33652, distro source indexes, package metadata. Public code search and source packages available, though full-archive scanning large.
- **cpu_feasibility:** Medium. Trigger demonstration minutes and 2-3 GB RAM. Source census and static analysis 20-40 CPU-hours. Proving absence of reachable callers impossible from static scan alone.
- **estimated_cpu_hours:** 20-40.
- **main_risks:** No dated decider; negative census cannot prove safety; most callers may pass fixed compile-time lengths, yielding weak result; severity is judgment about deployment context; derived 9.8 scores may be corrected already; maintainers already analyzed exploitability.
- **falsification_tests:** If unprivileged remote path in widely deployed package passes attacker-sized length near INT_MAX to EVP_EncodeBlock after ~2 GB allocation, Medium/Critical justified. If all analyzed callers pass bounded or small lengths, OpenSSL Low supported. If no callers exist outside tests, impact negligible.
- **plausible_citing_communities:** distribution security teams; applied cryptography and TLS implementers; vulnerability scoring/SSVC researchers; SBOM and software-supply-chain analysts.
- **gate_status:** G0 pass; G1 fail (no dated decision); G2 medium; G3 pass; G4 medium-low.
- **kill_or_shelve_reason:** Not qualifying opportunity unless NVD/CISA announces review or real reachable caller emerges. Keep as commentary target only.
- **next_action:** Monitor CVE record changes; if pursuing, start with 30 highest-exposure Debian packages using EVP_EncodeBlock rather than full archive.

---

## W2-05: Prediction Tournament, forecasting social-science RCT effect sizes

- **candidate_id:** W2-05
- **domain:** economics / statistics / metascience / forecasting competition
- **working_title:** Can computational and LLM methods forecast unseen social-science RCT effect sizes from pre-analysis plans and beat transparent baselines?
- **contested_question:** Do computational models trained on open literature and pre-analysis plans predict held-out RCT effect sizes with lower error than simple empirical-Bayes or published-literature baselines, or do publication bias and study heterogeneity erase the advantage?
- **current_belief_or_dispute:** Official site: open competition to forecast results of randomized controlled trials from pre-analysis plans; $500k Progress Prize 1 across Open and Reproducible divisions. Organizers say recent work suggests LLMs forecast survey-experiment effects no worse than human forecasters and fine-tuned methods forecast causal effect sizes more accurately than off-the-shelf models, but models inherit publication bias and there is an accuracy-interpretability trade-off. Claim unverified prospectively: no forecasts yet scored against unseen experimental results. Key uncertainty is whether survey-experiment and in-sample findings transfer to field RCT effect sizes.
- **named_deciding_body:** The Agency Fund with Stanford University, Northwestern University, University of Toronto, 3ie, Social Science Prediction Platform and Social Science Research Council.
- **decision:** leaderboard rounds scoring submitted forecasts and distributions against resolved RCT effects; intermediary prizes and final winners.
- **decision_date:** tournament opens December 2026; submission deadline March 2027; multi-round resolution Mar-Dec 2027; Round 1 May 2027, Round 2 August 2027, Round 3 November 2027; winners January 2028. Site says dates indicative and subject to change.
- **date_confidence:** provisional dates confirmed on primary page; final award falls January 2028, outside 12-month window, but three scored decisions fall within 2027.
- **decision_clock_primary_source:** Prediction Tournament, Forecast the results of social science RCTs. URL https://www.predictiontournament.org/ fetched 2026-12-20. Timeline lists opens Dec 2026, deadline Mar 2027, rounds May/Aug/Nov 2027, winners Jan 2028; explicitly says dates indicative and subject to change.
- **primary_sources_read:**
  - Prediction Tournament official site. URL https://www.predictiontournament.org/ fetched 2026-12-20. Establishes $500k Progress Prize 1; Open and Reproducible divisions; timeline; publication-bias and accuracy-interpretability caveats; organizers.
- **closest_existing_work:** Social Science Prediction Platform; human forecasting of social-science results; LLM survey-experiment forecasting; causal-effect meta-analysis and empirical-Bayes priors. Tournament itself new; no scored prospective benchmark yet.
- **priority_and_novelty_assessment:** High policy relevance, high novelty for transparent CPU baseline. But contest entry more than refutation of wrong public claim. Best contribution is reproducible non-LLM baseline calibrating what LLM teams must beat.
- **proposed_new_result:** Register in Reproducible division. Build CPU-only baseline from pre-analysis-plan features and public registry metadata: regularized regression or empirical Bayes shrinkage using study design, sample size, outcome family, setting and prior literature. Pre-register scoring and calibration metrics. Submit distributions, compare with leaderboard and LLM entries each round. Release pipeline.
- **decision_changed:** Whether leaderboard performance genuinely exceeds transparent statistical baseline; may temper claims that LLM forecasting is new capability.
- **data_and_inputs:** Prediction set provided after registration; open-access literature training data; public RCT registry metadata and pre-analysis plans; tournament scoring rules. Access gated to registered participants.
- **cpu_feasibility:** High for statistical baseline, 20-40 CPU-hours. Running or fine-tuning LLMs on 16 GB CPU not feasible for competitive Open division; quantized small models possible but not central.
- **estimated_cpu_hours:** 20-40 for baseline.
- **main_risks:** Dates provisional and final winners January 2028; data access gated; outcomes may resolve late; GPU teams may dominate; baseline may be too weak to be interesting; no public wrong claim yet.
- **falsification_tests:** LLM/computational advantage supported if top reproducible models beat our pre-registered baseline by pre-specified margin in mean log score or CRPS across Round 3 with calibrated intervals. Baseline sufficient if gap within noise or vanishes after calibration.
- **plausible_citing_communities:** development economics and impact evaluation; forecasting and proper-scoring researchers; metascience and publication-bias scholars; applied LLM evaluation.
- **gate_status:** G0 medium (unverified prospective claim, not wrong public number); G1 pass with provisional dates; G2 pass for baseline only; G3 uncertain/gated; G4 pass.
- **kill_or_shelve_reason:** Shelve if registration or data access denied, or rounds slip past 2027. Keep as high-upside watchlist because milestones hard.
- **next_action:** Register interest now; inspect scoring rules and prediction-set license; pre-register baseline before receiving test labels.

---

## W2-06: CASP17 multimer ranking and agentic stoichiometry

- **candidate_id:** W2-06
- **domain:** computational structural biology / protein complexes / benchmark integrity
- **working_title:** Does the CASP17 multimer leaderboard and StoiAgent 75% top-1 stoichiometry accuracy demonstrate generalizable complex prediction, or reflect retrospective target composition and system imbalance?
- **contested_question:** Is StoiAgent reported 75.0% top-1 accuracy on 56 CASP17 complex targets and kozakovvajda official rank-1 multimer performance evidence of generalizable stoichiometry and assembly modeling, or driven by repeated targets from few biological systems and retrospective evaluation?
- **current_belief_or_dispute:** CASP17 official Protein Multimers overall leaderboard lists kozakovvajda rank 1 (62 targets, average Z-score 0.674, sum 41.810), Yang-Server rank 2 (avg 0.609), Yang-Multimer rank 3 (avg 0.561); AF3 Baseline rank 53 (61 targets, avg -0.123). Scores use assessors six-component formula. Separately, StoiAgent preprint by Liu, Neupane and Cheng (bioRxiv, 2026-11-18, DOI 10.64898/2026.11.17.767325) reports 75.0% top-1 on 56 CASP17 protein complex targets, a 23.2 percentage-point improvement over PreStoi with AlphaFold3 ranking (51.8%), matching StoPred, with top-3 85.7% vs 80.4% and top-5 87.5% vs 85.7%. Indexed secondary summary says targets came from 34 biological systems and minimal-copy baseline was 53.6%; those two numbers not independently verified from full text. Dispute: retrospective set composition, imbalance toward common stoichiometries, literature leakage, and whether LLM evidence retrieval generalizes to unseen complexes.
- **named_deciding_body:** CASP17 multimer assessor and CASP organizers; Proteins special issue editors; future CASP18 category design.
- **decision:** published CASP17 multimer assessment and special-issue papers; whether stoichiometry/assembly confidence claims endorsed or qualified.
- **decision_date:** results live 2026-11-29; conference 2026-12-01 to 12-04 already held. Assessment papers expected 2027, exact date not announced.
- **date_confidence:** confirmed for results/conference; estimated for 2027 papers.
- **decision_clock_primary_source:** CASP17 home, URL https://predictioncenter.org/casp17/ fetched 2026-12-20. Results and leaderboards posted; assessments and results published in special issue lately Proteins; conference Rome Dec 4, 2026. No publication date stated.
- **primary_sources_read:**
  - CASP17 Protein Multimers overall leaderboard. URL https://predictioncenter.org/casp17/leaderboard_multimer_all.cgi fetched 2026-12-20. Establishes exact group rankings, averages and AF3 baseline.
  - CASP17 home and parseable results links. URL https://predictioncenter.org/casp17/ fetched 2026-12-20. Establishes official results posted, conference dates, special issue venue.
  - Liu, Neupane, Cheng, Accurate and interpretable protein complex stoichiometry prediction through agentic AI with StoiAgent. URL https://www.biorxiv.org/content/10.64898/2026.11.17.767325v1 dated 2026-11-18; abstract fetched 2026-12-20. Establishes 75.0% top-1 on 56 CASP17 targets; 51.8% PreStoi+AF3; top-3/top-5 comparisons; Qwen3.6-27B backbone and evidence integration.
- **closest_existing_work:** CASP16 multimer assessment; AF3 multimer baselines; StoPred, PreStoi and earlier stoichiometry predictors; StoiAgent preprint. No independent target-clustered significance audit located.
- **priority_and_novelty_assessment:** Medium-high priority, medium-high novelty. Fresh results and public per-target data enable statistical audit within weeks. But no public dispute yet and assessors may already adjust for difficulty.
- **proposed_new_result:** Parse official per-target scores. Estimate uncertainty by cluster bootstrap over biological systems and by target-level sign/win rates against AF3 baseline and runner-up. Recompute ranking sensitivity to excluding redundant systems, easy targets and literature-rich folds. Audit StoiAgent if predictions and target metadata public: compare against majority/minimal-copy and size-only baselines, calibrate confidence, measure top-k gains per system rather than per target.
- **decision_changed:** How strongly CASP17 papers and news frame agentic stoichiometry and multimer rankings as generalizable; may affect CASP18 assessment design.
- **data_and_inputs:** Official CASP17 parseable data and leaderboards; target lists and difficulty classes; StoiAgent preprint, predictions if released. All public.
- **cpu_feasibility:** High. Statistical reanalysis and parsing 10-30 CPU-hours; no model inference needed. Optional small open-weight baseline would need more RAM but not required.
- **estimated_cpu_hours:** 10-30.
- **main_risks:** Official assessment already presented; StoiAgent preprint may not release per-target predictions; clustering metadata may be incomplete; target composition criticism could be obvious; leaderboard score formula not directly comparable to top-1 accuracy.
- **falsification_tests:** Generalization claim strengthened if top-1/top-k advantage persists under system-cluster bootstrap, after excluding dominant stoichiometry classes, and against minimal-copy baseline with lower confidence bound above baseline. Weakened if confidence intervals overlap baselines or gain concentrates in few systems/families. Ranking robust if kozakovvajda stays top under leave-system-out resampling.
- **plausible_citing_communities:** protein-complex prediction and docking; AI-agent methods for structural biology; benchmark evaluation and statistics; drug-discovery structural biology.
- **gate_status:** G0 pass (fresh quantitative claim, not yet public controversy); G1 uncertain/estimated 2027; G2 pass; G3 pass; G4 medium-high.
- **kill_or_shelve_reason:** Shelve if special-issue assessment appears before audit or predictions remain closed. Keep as strong secondary because data public now.
- **next_action:** Download parseable per-target multimer results; recover biological-system mapping; register analysis thresholds; check StoiAgent supplementary release.

---

## W2-07: CAMI III longitudinal human gut strain recovery

- **candidate_id:** W2-07
- **domain:** metagenomics / bioinformatics benchmarking / clinical microbiology
- **working_title:** Can current short- and long-read methods recover strain-level taxonomic profiles in longitudinal human gut samples with novel genomes?
- **contested_question:** Do current profilers and binners accurately resolve related strains and cross-domain taxa across four repeated samples from nine individuals, or do strain-level errors and viruses/Archaea weaknesses found in CAMI II persist?
- **current_belief_or_dispute:** CAMI II abstract (Nat Methods 2022) analyzed 5,002 results from 76 program versions. Substantial assembly improvements occurred, some from long reads, but related strains remained challenging for assembly and genome recovery by binning; profilers excelled at higher bacterial ranks but underperformed for viruses and Archaea; clinical pathogen detection needed reproducibility improvements. CAMI III launched 2026-07-14 with Longitudinal Human Gut dataset from nine individuals, four stool metagenomes each, short and long reads, novel microbial genomes, multiple domains. Assembly closed 2026-10-14; binning and profiling close 2027-01-31. Whether newer methods solve prior strain-level weaknesses unverified until scoring.
- **named_deciding_body:** CAMI III organizers and independent assessors, McHardy lab/Helmholtz HIRI and partners.
- **decision:** CAMI III challenge results and published assessment of best-performing methods.
- **decision_date:** submission deadline 2027-01-31 confirmed; results/publication later in 2027 estimated.
- **date_confidence:** confirmed deadline; estimated results date.
- **decision_clock_primary_source:** CAMI III Challenges begin, URL https://cami-challenge.org/cami-iii-challenges/ posted 2026-07-14, updated 2026-08-03, fetched 2026-12-20. Dataset design, novel genomes, challenge rules, remaining challenges close 2027-01-31.
- **primary_sources_read:**
  - CAMI III Challenges begin. URL https://cami-challenge.org/cami-iii-challenges/ dated 2026-07-14/updated 2026-08-03. Nine individuals, four samples each, short/long reads, novel genomes, binning/profiling deadline 2027-01-31.
  - CAMI home and announcements. URL https://cami-challenge.org/ fetched 2026-12-20. CAMI III open; assemblies released 2026-10-15; gold standard and real assemblies available for binning/profiling; deadline Jan 31 2027; portal stats.
  - Meyer et al., Critical Assessment of Metagenome Interpretation: the second round of challenges, Nat Methods 19:429-440. URL https://pubmed.ncbi.nlm.nih.gov/35396482/ dated 2022. CAMI II findings on related strains, viruses/Archaea and reproducibility.
- **closest_existing_work:** CAMI I/II, CAMI Benchmarking Portal NAR 2025, AMBER/OPAL metrics, strain-aware assembler specification, mOTUs/MetaPhlAn/MetaWRAP and long-read tools. No CAMI III assessment yet.
- **priority_and_novelty_assessment:** Medium priority, medium novelty. Hard submission deadline and clear biological question. But no published wrong claim to overturn and gold truth may be hidden until after scoring; results are natural decider.
- **proposed_new_result:** On public toy dataset and released real assemblies, run pre-registered panel of open CPU tools with strain-aware metrics. Quantify baseline strain-level precision/recall and longitudinal consistency; predict which CAMI III claims survive. After results release, compare submitted rankings with baseline and audit whether gains come from long reads or reference leakage.
- **decision_changed:** Whether clinical microbiome studies can rely on current strain profilers; informs tool choice and CAMI assessment conclusions.
- **data_and_inputs:** CAMI III challenge data after registration; toy dataset public; assemblies and gold standards for binning/profiling released; reference databases NCBI and GTDB R226. Taxonomic profiling truth likely held by organizers.
- **cpu_feasibility:** Medium. Nine samples x short/long reads may be tens of GB. Reference-based profiling fits 16 GB with care; de novo assembly/binning long reads may exceed RAM or time. Audit of final results lighter.
- **estimated_cpu_hours:** 20-50 selected profiling/binning baselines; could exceed with long-read assembly.
- **main_risks:** No contested numeric claim yet; data access requires registration and terms; large inputs and memory; top methods may use GPU or huge indexes; results may not appear until late 2027; novelty low if only benchmarking known tools.
- **falsification_tests:** If selected current profilers reach high strain-level F1 and longitudinal stability across all nine individuals, including viruses/Archaea, CAMI II limitation overcome. If performance remains low or collapses on novel strains, persistence claim confirmed. Ranking unstable if tool differences smaller than bootstrap uncertainty across individuals.
- **plausible_citing_communities:** metagenomics tool developers; clinical and translational microbiome researchers; long-read sequencing methods; benchmarking and reproducibility groups.
- **gate_status:** G0 uncertain (unverified prospective claim); G1 pass deadline, estimated results; G2 medium; G3 uncertain/gated; G4 medium.
- **kill_or_shelve_reason:** Keep as watchlist until results or unless CPU baseline can be completed before 2027-01-31. Kill if registration/data terms block independent use.
- **next_action:** Register and inspect data sizes; start with profiling only on toy dataset; define strain-aware baseline and longitudinal consistency metrics.

---

## W2-08: Flucasting 2026/27, human crowd vs statistical influenza forecasts

- **candidate_id:** W2-08
- **domain:** forecasting competition / public-health statistics
- **working_title:** Do Metaculus community forecasts add accuracy beyond CDC FluSight statistical ensembles for 2026/27 seasonal influenza?
- **contested_question:** Do human crowd forecasts of state-level peak hospitalization rate and timing beat or incrementally improve on FluSight ensemble and simple seasonal baselines under proper scoring?
- **current_belief_or_dispute:** Flucasting Tournament 2026/27 is run by Metaculus with University of Virginia Biocomplexity Institute; $5,000 prize pool for top forecasters; questions cover state-level peak hospitalization rates and peak timing, scored against finalized CDC FluView ILINet hospitalization data after season. Metaculus says public health mostly relies on computational models and human forecasts add missing human judgment. That is plausible but unverified incremental-skill claim: forecast ensembles are hard to beat, and crowd gains may be zero or negative once statistical ensembles included. Exact wording and prize details come from indexed search results because metaculus.com returned 403 on direct fetch; treat as indexed-primary pending browser check.
- **named_deciding_body:** Metaculus and UVA Biocomplexity Institute (Flucasting organizers).
- **decision:** prize winners and end-of-season scoring against finalized CDC data; any published analysis of human vs model skill.
- **decision_date:** cutoff June 1, 2027 confirmed in indexed tournament rules; final scoring and awards later in 2027, exact date unverified.
- **date_confidence:** confirmed cutoff from indexed primary; estimated scoring date.
- **decision_clock_primary_source:** Metaculus Flucasting Tournament 2026/27, URL https://www.metaculus.com/tournament/flucasting/ indexed search result; direct fetch 403 on 2026-12-20. Indexed evidence: deadline June 1, 2027; $5,000 prize pool; UVA Biocomplexity Institute partner; scored against finalized CDC flu hospitalization data.
- **primary_sources_read:**
  - Metaculus Flucasting tournament page (indexed only). URL https://www.metaculus.com/tournament/flucasting/ indexed 2026-12-20; direct 403. Establishes deadline, prize, organizer, scoring target as indexed. Re-verify in browser.
  - CDC FluSight forecasts and FluView hospitalization data, URL https://www.cdc.gov/flu-forecasting/ not fetched this pass. Public historical forecast archives and final observations; availability assumed, verify.
- **closest_existing_work:** CDC FluSight ensemble and challenge evaluations; Metaculus flu tournaments; human judgment in forecasting literature; probabilistic scoring literature. No incremental-skill decomposition for this tournament located.
- **priority_and_novelty_assessment:** Low-medium priority, medium-low novelty. Clean public scoring question and hard cutoff, but recurring seasonal contest, not contested theorem or policy decision. Best as lightweight CPU forecasting project.
- **proposed_new_result:** Download archived FluSight model forecasts and Metaculus community distributions. Score WIS, interval coverage and peak timing against final data. Test incremental value of crowd median over FluSight ensemble and seasonal historical baseline via paired differences and state-level bootstrap.
- **decision_changed:** Whether organizers can claim human judgment adds signal; informs whether public-health agencies should allocate forecaster attention.
- **data_and_inputs:** Metaculus question and forecast histories via public API or archive; CDC FluSight archives and final FluView ILINet data; state population denominators.
- **cpu_feasibility:** High, 10-25 CPU-hours. Network access and API terms main constraints.
- **estimated_cpu_hours:** 10-25.
- **main_risks:** Metaculus API/archive may be hard to access; crowd distributions may overlap UVA ensemble and not be independent; final data revisions; small number of states/season; prize contest lacks publication; claim wording unverified direct.
- **falsification_tests:** Human incremental skill supported if crowd median beats FluSight ensemble on WIS by pre-specified margin across states with 95% bootstrap interval excluding zero. If difference interval includes zero or crowd loses on peak timing, no added-skill claim. If data cannot be archived reproducibly, kill.
- **plausible_citing_communities:** infectious-disease forecasting; judgment-and-ensemble researchers; public-health preparedness; Metaculus forecasting community.
- **gate_status:** G0 medium-low; G1 pass cutoff, estimated results; G2 pass; G3 uncertain API; G4 medium-low.
- **kill_or_shelve_reason:** Low priority versus top 3. Kill if forecast archives inaccessible or tournament rules differ from indexed summary.
- **next_action:** Verify page in browser; test Metaculus API for community forecast history; pull FluSight archive before investing.

---

## W2-09: DREAM Cell Map Challenge generalization

- **candidate_id:** W2-09
- **domain:** computational biology / multimodal cell mapping / DREAM challenge
- **working_title:** Do models predicting held-out cell-map measurements from public perturbational transcriptomics and imaging generalize across cell states and cell lines?
- **contested_question:** Can multimodal models trained on public CM4AI/AnVIL data accurately predict held-out cell-state measurements, or does performance collapse on unseen perturbations and cell lines?
- **current_belief_or_dispute:** DREAM Challenge for Cell Mapping was announced to run from June 2026 through final testing ending February 1, 2027; participants develop models using public data to predict held-out cell-mapping outputs. Indexed summaries place final submission around 2027-02-01 and results or winner presentation at DREAM conference 2027. Organizers implicit quantitative claim, that current multimodal models generalize to unseen cell states, is unverified until final scoring. Exact prediction target and organizer list not directly fetched; direct dreamchallenges.org returned 403. Treat technical specifics as indexed-only.
- **named_deciding_body:** DREAM Challenges with CM4AI and AnVIL partners.
- **decision:** final held-out scoring, leaderboard ranking and conference presentation.
- **decision_date:** final testing ends 2027-02-01 confirmed in indexed sources; results later in 2027 estimated.
- **date_confidence:** confirmed cutoff from indexed primary; estimated results.
- **decision_clock_primary_source:** DREAM Challenge for Cell Mapping, URL https://www.dreamchallenges.org/cell-map-challenge/ indexed 2026-12-20; direct fetch 403. Indexed evidence: challenge runs June 2026 through final testing ending February 1, 2027. Re-verify exact URL and text in browser.
- **primary_sources_read:**
  - DREAM Cell Map Challenge page (indexed only). URL https://www.dreamchallenges.org/cell-map-challenge/ indexed 2026-12-20; direct 403. Establishes run period and final testing cutoff as indexed, not directly verified.
- **closest_existing_work:** CM4AI multimodal cell atlas; AnVIL Cell Painting; existing DREAM challenges on single-cell perturbation prediction; foundation models for cell morphology. No final assessment yet.
- **priority_and_novelty_assessment:** Medium relevance, low near-term feasibility. Results fresh in February 2027, but CPU-only resource mismatched to training these models. Only statistical leaderboard audit realistic.
- **proposed_new_result:** After final results, audit leaderboard uncertainty by cluster bootstrap over cell lines and perturbation classes; test whether top rank separated from simple mean or nearest-neighbor baselines; quantify generalization gap between seen and unseen cell lines. Requires organizers to publish predictions or per-target scores.
- **decision_changed:** Whether DREAM rankings support broad cross-cell-line generalization claims or only in-distribution interpolation.
- **data_and_inputs:** Public CM4AI transcriptomic embeddings, AnVIL Cell Painting images, challenge train/test splits and leaderboard scores. Some datasets large; predictions may be private until close.
- **cpu_feasibility:** Low-medium. Full training and image embedding require GPU or large storage, outside budget. Post-hoc score audit on published per-target results CPU-light if data released. Public data download may exceed 60 GB.
- **estimated_cpu_hours:** 5-15 for post-hoc audit if scores released; training infeasible.
- **main_risks:** Direct page unverified; cutoff imminent so cannot enter; data gated/large; results may be presented only at conference; no per-target public data; no public wrong claim.
- **falsification_tests:** Generalization supported if top models beat simple baselines on held-out cell lines with clustered confidence intervals excluding zero. If gain exists only within cell lines or seen perturbations, broad claim weakens. Kill if no per-target results public.
- **plausible_citing_communities:** single-cell and imaging profiling; AI drug discovery and cell foundation models; DREAM benchmarking community; computational pathology.
- **gate_status:** G0 weak/medium; G1 pass cutoff from indexed source; G2 uncertain/low; G3 uncertain; G4 medium.
- **kill_or_shelve_reason:** Watchlist only. Kill unless per-target final scores and metadata released by mid-2027.
- **next_action:** Verify challenge page in browser; check data-use terms and whether final leaderboard includes per-target scores.

---

## W2-10: Alpoge-Anonymous-Claude 41 Lean proofs, kernel acceptance vs semantic fidelity

- **candidate_id:** W2-10
- **domain:** formal mathematics / Lean 4 / proof verification
- **working_title:** Do independently kernel-checked 41 Lean statements faithfully express the announced mathematical results, and are the proofs genuinely new?
- **contested_question:** Does passing all kernel and comparison checks show the announced results are established as intended, or does unresolved statement-fidelity and novelty audit leave mathematical claims open?
- **current_belief_or_dispute:** Sutherland verification page, last updated 2026-12-16 16:08 UTC, says all checks finished. Covers 14 tarballs received 2026-12-12, readable edition of 15 Lean projects, Lean v4.34.1 and Mathlib d13f23b7. All 41 published statements proved by 59 theorems in 56 proof files; all 448 checks across eight checkers pass; all 50 whole-closure replays by Lean kernel and lean4lean pass; targets depend only on Lean three standard axioms. Page explicitly says this shows Lean accepts proofs of published statements, while whether those statements say what is intended is a separate question, not settled there. It also lists 11 short files relating further theorems to Formal Conjectures: for 14 declarations as formalized there, for 2 the negation, and for 8 a partial result; these bridge files check no proof. Independent semantic review and novelty relative to literature not yet public.
- **named_deciding_body:** No single adjudicator. Mathematical community peer review, Formal Conjectures maintainers for bridge annotations, journal or arXiv review if submitted.
- **decision:** informal acceptance or correction of 41 claims and Formal Conjectures relationships; no scheduled vote or publication deadline located.
- **decision_date:** none dated. Verification page already published 2026-12-16. Any peer review date unknown.
- **date_confidence:** speculative for any decision; confirmed for verification page update.
- **decision_clock_primary_source:** Verification of the Alpoge-Anonymous-Claude Lean proofs, URL https://math.mit.edu/~drew/alpoge-anon-claude/index.html last updated 2026-12-16 16:08 UTC; fetched 2026-12-20. All checks finished; explicit caveat intended meaning not settled; no future deadline.
- **primary_sources_read:**
  - Andrew Sutherland, Verification of the Alpoge-Anonymous-Claude Lean proofs. URL https://math.mit.edu/~drew/alpoge-anon-claude/index.html dated 2026-12-16. Establishes 41 statements, 59 theorems, 448 checks, 50 replays, standard axioms only; semantic fidelity explicitly outside scope; Formal Conjectures bridge counts.
- **closest_existing_work:** Sutherland verification page itself; public GitHub repository AndrewVSutherland/alpoge-anon-claude; Formal Conjectures bridge files; online mathematical commentary. Verification already public and thorough, so novelty window largely closed.
- **priority_and_novelty_assessment:** Low as autonomous quantitative test, high only as expert mathematical review. Kernel work done; remaining question semantic, not CPU-decidable. Public release would scoop any verification writeup.
- **proposed_new_result:** Statement-by-statement fidelity table mapping each of 41 Lean statements to informal claim, hypotheses, constants and asymptotic quantifiers; flag ambiguous or stronger/weaker formalizations; classify Formal Conjectures bridges. Expert human work, not CPU experiment.
- **decision_changed:** Whether mathematicians cite the 41 results as established; Formal Conjectures status annotations may change.
- **data_and_inputs:** Public Lean repository, tarballs, verification page, statement-only archive, Formal Conjectures. All public and already checked by Sutherland.
- **cpu_feasibility:** Kernel verification already performed and resource-intensive (14.6 million lines across duplicated projects). Re-running wasteful and may exceed 60 CPU-hours. Semantic audit not CPU-bound.
- **estimated_cpu_hours:** not applicable; CPU-hours wasted on duplicate checking.
- **main_risks:** No dated decider; semantic expertise outside scope; already public; possible claims weaker or different from newsworthy interpretation; no quantitative CPU test can decide intent.
- **falsification_tests:** Not numerical hypothesis. Formalization audit can show statement vacuous, misses hypothesis or proves only special case. Kernel checks already settle proof validity conditional on statements.
- **plausible_citing_communities:** formal proof assistants and mathlib; AI-for-mathematics; number theory and algebraic geometry; science journalism and metascience.
- **gate_status:** G0 weak (semantic claim, not quantitative); G1 fail; G2 fail/not applicable; G3 pass; G4 fail (already disclosed).
- **kill_or_shelve_reason:** Reject as opportunity. Keep only as context for why fast-moving public verification events are poor targets under novelty rule.
- **next_action:** None unless specific statement suspected of misformalization; then consult domain experts, not more compute.

---

## W2-11: Lean kernel soundness bug 17202

- **candidate_id:** W2-11
- **domain:** formal verification / proof-checker security / Lean kernel
- **working_title:** Universe-level confusion in Lean Bool.true fast-path yields zero-axiom proof of False in empty environments
- **contested_question:** Was universe-polymorphic Bool.true reflection bug a real kernel soundness failure affecting normal Lean developments, and is it fully fixed across Lean and independent checkers?
- **current_belief_or_dispute:** GitHub issue leanprover/lean4#17202, created 2026-12-15 06:40 UTC, title Kernel soundness bug: Bool.true fast-path in is_def_eq_core ignores universe levels (zero-axiom proof of True = False). Report shows type_checker.cpp checks only name of Bool.true, not universe levels; in empty/prelude environment declaring universe-polymorphic Bool.true, Bool.true.{1} and Bool.true.{0} become definitionally equal, collapsing Type 1 into Type 0 and proving False. Report notes normal files importing Init.Prelude unaffected because Init defines monomorphic Bool.true. Issue closed same day 2026-12-15 08:26 UTC. v4.37.1 released 2026-12-17. Original bug resolved, not open contested claim. Residual question about alternate checkers unverified here.
- **named_deciding_body:** Lean FRO / Lean 4 kernel maintainers.
- **decision:** patch and release. Already occurred; issue closed and next patch released.
- **decision_date:** closed 2026-12-15; v4.37.1 released 2026-12-17. No future decision needed.
- **date_confidence:** confirmed.
- **decision_clock_primary_source:** GitHub issue leanprover/lean4#17202, URL https://api.github.com/repos/leanprover/lean4/issues/17202 created 2026-12-15T06:40:45Z, closed 2026-12-15T16:29:05Z. Establishes exact bug, reproduction, closure.
- **primary_sources_read:**
  - Lean 4 issue 17202 and timeline API. URL https://github.com/leanprover/lean4/issues/17202 dated 2026-12-15. Bug details, reproduction, closed same day.
  - Lean 4 v4.37.1 GitHub release metadata. URL https://github.com/leanprover/lean4/releases/tag/v4.37.1 published 2026-12-17T13:52:55Z. Patch release exists after closure; detailed notes not extracted.
- **closest_existing_work:** Issue report and fix; Lean kernel history of soundness bugs; independent checkers such as lean4lean and nanoda. Residual cross-checker impact not verified in this pass.
- **priority_and_novelty_assessment:** Zero as forward-looking opportunity. Resolved vulnerability with already shipped fix. Only cross-checker differential audit could be novel, and that is security disclosure response rather than 2027 decision.
- **proposed_new_result:** Not recommended. Optional: differential test alternate checkers on minimized exploit; confirm patched Lean rejects. Likely already done by maintainers.
- **decision_changed:** None remaining; fix already decided.
- **data_and_inputs:** Public issue and Lean source. Tiny.
- **cpu_feasibility:** High, minutes to hours, but pointless for decision impact.
- **estimated_cpu_hours:** 1-5.
- **main_risks:** Already fixed and public; any writeup duplicates maintainer disclosure; no 12-month decider; exploit only affects exotic empty/prelude environments, not normal Mathlib.
- **falsification_tests:** Already falsified as vulnerability by reproduction; fix can be tested by patched build rejecting proof. Not research forecast.
- **plausible_citing_communities:** proof-assistant security; formal verification; vulnerability databases.
- **gate_status:** G0 pass but resolved; G1 fail; G2 pass; G3 pass; G4 fail.
- **kill_or_shelve_reason:** Reject. Model example of resolved-by-authors event that fails contested/not-yet-resolved rule.
- **next_action:** None.

---

## W2-12: Linux kernel CVE surge, actionable risk signal or inflated count?

- **candidate_id:** W2-12
- **domain:** open-source security / kernel maintenance / vulnerability metrics
- **working_title:** Does the Linux kernel CNA rapid CVE assignment measure actionable vulnerability risk, or overcount low-reachability bugfixes and AI-assisted reports?
- **contested_question:** What fraction of Linux kernel CVEs corresponds to attacker-reachable security defects versus defensive bugfix labels, and is the rising count a useful risk metric?
- **current_belief_or_dispute:** Official kernel documentation CVEs says CVE usefulness for kernel declined because numbers often assigned inappropriately, outside pressures and abuses led kernel community to take control of assignments, and CNA is overly cautious and assigns CVE numbers to any bugfix team identifies as potentially security-relevant. It explicitly says almost any bug may be exploitable and possibility often not evident when fixed, explaining large number. Critics argue counts inflated by IDs for fixes with no plausible attacker path, duplicate or AI-generated reports, and retroactive stable backports; defenders argue count reflects large codebase and defensive disclosure. Quantitative dispute over what fraction is real remains unresolved. No dated review located.
- **named_deciding_body:** Linux kernel CVE assignment team and Technical Advisory Board; no scheduled vote or review found.
- **decision:** any revision to CVE assignment policy or public risk guidance.
- **decision_date:** none located.
- **date_confidence:** unverified.
- **decision_clock_primary_source:** CVEs, The Linux Kernel documentation, URL https://www.kernel.org/doc/html/latest/process/cve.html fetched 2026-12-20. Establishes policy of assigning CVEs to potential security fixes, explicit overly cautious rationale, no review date.
- **primary_sources_read:**
  - Linux kernel documentation, CVEs. URL https://www.kernel.org/doc/html/latest/process/cve.html fetched 2026-12-20. Official CNA policy and rationale for large CVE count.
- **closest_existing_work:** linux-cve-announce archives; kernel CNA statistics; CVE Program and CISA scoring; many 2026 commentary pieces on vulnerability counts and AI-assisted bug reports. No definitive stratified reachability study located.
- **priority_and_novelty_assessment:** High public interest, medium research novelty, zero clock. Stratified audit could be widely cited by distros and vulnerability-management vendors, but absent review it is commentary rather than forecast.
- **proposed_new_result:** Scrape linux-cve-announce archive and kernel git history. Classify random stratified sample by bug class, reachability, subsystem, stable backport status and fix size. Estimate proportion requiring local privileged access or rare configuration. Publish open coding manual and inter-rater checks. Compare counts with CISA KEV and distro severity.
- **decision_changed:** How security teams and boards interpret kernel CVE counts; may feed CNA policy debate if one arises.
- **data_and_inputs:** Public linux-cve-announce archives, CVE JSON, kernel git, CISA KEV, distro trackers. All public.
- **cpu_feasibility:** High for scraping and statistical analysis, 10-25 CPU-hours; manual classification human time.
- **estimated_cpu_hours:** 10-25.
- **main_risks:** No decider or clock; classification subjective; reachability cannot be proven; huge volume and duplicates; could be seen as attacking cautious disclosure; AI-report controversy may change quickly; no single quantitative public claim from named disputant verified here.
- **falsification_tests:** If stratified random sample finds substantial fraction of CVEs lack any plausible attacker-triggered path under standard threat models, count-inflation critique supported for risk ranking. If most affect commonly reachable code or correspond to memory-safety fixes, cautious assignment justified. Inter-rater disagreement above threshold makes metric too noisy for inference.
- **plausible_citing_communities:** Linux security and distro maintainers; vulnerability management and SBOM vendors; empirical security measurement; AI-assisted vulnerability research.
- **gate_status:** G0 medium (real policy dispute, quantitative question unverified); G1 fail; G2 pass; G3 pass; G4 medium.
- **kill_or_shelve_reason:** Shelve unless TAB or CNA announces policy review. Not qualifying dated opportunity now.
- **next_action:** Only monitor kernel CNA announcements; no investment before decider exists.

---

## Rejected and screened out

- **Hadamard matrix order 668 claimed proof (2026-12-12).** Public claim and rapid coverage; no named 2027 adjudicator located. Likely to become already-resolved result, same failure mode as round 1. Reject.
- **Erdos unit-distance or AI Erdos disproof claims.** Public discussion already crowded; mathematical truth not decided by dated body. Reject under G1/G4.
- **Post-quantum DNSSEC and other IETF drafts.** Already covered by round 1 scout5 and round 2 peers; excluded to avoid duplicate domain.
- **CASP17 ligand generalization.** Already C5-03 in round 1. This scout uses distinct multimer/stoichiometry claim only.
- **VCC 2027, SVCv4, Pfam/UniProt.** Already round 1 bio candidates. Excluded.
- **M7 forecasting competition.** No 2027 primary schedule confirmed. Watchlist only.
- **INFORMS ENRE Energy Analytics Challenge.** Dated 2027 final not verified primary in this pass; likely team competition with gated data, weak contested claim. Not dossed.
- **NANOGrav 15-year spectral characterization.** Fresh physics result but no named dated 2027 decision verified; lower priority than DESI. Watchlist.

## Bottom line

Only W2-01 and W2-03 currently combine dated decider, explicit contested quantitative claim, public code/data and CPU-only independent test within budget. W2-02 is highest-impact physics watch item but depends on unannounced DR3 timing. W2-04 has crispest disputed number but no decider. W2-05 and W2-06 are credible second-tier options. Several formally impressive 2026 verification events (W2-10, W2-11) fail because verification already happened in public.
