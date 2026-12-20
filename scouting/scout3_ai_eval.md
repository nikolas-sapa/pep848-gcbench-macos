# Scout 3: AI evaluation, benchmarks, and model reliability

**Scout:** ROLE A, opportunity scout  
**Live date:** 2026-12-20  
**Scope:** contested evaluation claims with a named decision-maker and a plausible decision inside 12 months  
**Constraint:** solo researcher, CPU-only, no frontier weights or APIs assumed

## Reading notes

- Primary pages were fetched on 2026-12-20. Publication dates below are those displayed by the source or returned by its API. "Accessed" means the page had no reliable displayed publication date.
- **Date confidence:** `confirmed statutory` means fixed in law; `scheduled target` means the organizer announced a target, not a guarantee; `estimated` means Scout's inference from cadence or activity; `unannounced` means no date was located.
- **Gate definitions are my guesses**, because the mission did not define G0-G4. I use: **G0** concrete falsifiable claim; **G1** named decider plus credible decision inside 12 months; **G2** decisive CPU-only test with accessible data/artifacts; **G3** meaningful advance over closest work; **G4** at least three plausible citing communities and manageable execution risk. `uncertain` is used where data access, timing, or novelty is not settled.
- Predictions below are explicitly speculative. Published numbers are sourced; proposed outcomes are not findings.
- I found no evidence that any listed benchmark organizer has adopted a proposed result from this dossier. "Novelty" means I did not locate a prior paper doing the specific test; absence of a located paper is not proof of absence.

## Top three strongest candidates

1. **C3-01, ARC-AGI-4 and RHAE sensitivity.** The only candidate with an explicit near-term launch target (Q1 2027) tied directly to the benchmark's scoring design. ARC-AGI-3 publishes the exact RHAE formula, and its docs make a falsifiable "limited outlier influence" claim. A CPU Monte Carlo and public-scorecard reanalysis can test that claim before the next benchmark generation ships. Broad citation surface: benchmark design, agent efficiency, statistics, evaluation policy.
2. **C3-02, FrontierMath Erdos dynamic-saturation and cutoff filtering.** The fastest-moving empirical clock found: 68 problems were open in August 2026, and Epoch's page last updated 2026-12-16 says 26 have since been solved. Epoch explicitly contemplates filtering solved problems before later models' training cutoffs. Public solve records and transcripts permit a CPU-only study of how filtering and retirement rules change scores, trends, and rankings. Extremely high current salience.
3. **C3-08, Agent Arena Index anchoring and day effects.** Arena released the paper, 10,000-session data, and `arena-rank` code on 2026-12-18, one day after another methodology change. This is the most reproducible large-scale target: outcomes are under 1 MB and full sessions about 1.2 GB. A solo researcher can recompute anchored versus unanchored weekly boards, quantify release-to-release drift for models observed on few days, and deliver a result before the next refresh. It passes all five guessed gates cleanly.

**First alternate:** C3-04, Terminal-Bench 4.1 regrade. It has an unusually crisp published claim to test, and the open v5.0 milestone was 52% complete on 2026-12-17, but it lacks a due date.

## Portfolio at a glance

| ID | Short title | Deciding body | Decision date | Confidence | Priority |
|---|---|---|---|---|---|
| C3-01 | ARC-AGI-4 / RHAE sensitivity | ARC Prize Foundation | Q1 2027 target | scheduled target | P0 |
| C3-02 | FrontierMath Erdos moving panel | Epoch AI | Rolling; next refresh | estimated | P0 |
| C3-03 | METR TH2 acceleration robustness | METR | Next capability update / TH revision | estimated, no date located | P1 |
| C3-04 | Terminal-Bench 4.1 regrade equivalence | Terminal-Bench / Harbor | v5.0 milestone; no due date | estimated | P1 |
| C3-05 | SWE-bench Verified after de-adoption | SWE-bench team | Next Verified revision | unannounced / estimated | P1 |
| C3-06 | HLE-Diamond partition ranking | CAIS and Scale AI | Next HLE board revision | estimated | P1 |
| C3-07 | OSWorld 2.0 binary versus partial | OSWorld team | Next v2 leaderboard revision | estimated | P1 |
| C3-08 | Agent Arena anchored index drift | Arena | Next methodology refresh | estimated, high cadence | P0 |
| C3-09 | AA Intelligence Index version churn | Artificial Analysis | Next v5.x or v6 release | estimated, high cadence | P1 |
| C3-10 | LiveBench 2.0 reproducibility after bug | LiveBench maintainers | Next score-moving release | estimated, high cadence | P2 |
| C3-11 | tau-bench 1.x/2.0 leaderboard migration | Sierra / tau-bench team | Next leaderboard migration | estimated | P1 |
| C3-12 | Arena Safety judge and over-refusal gap | Arena | Next Safety Leaderboard release | estimated, priority stated | P2 |
| C3-13 | NIST AI 800-2 final uncertainty practice | NIST CAISI | Final publication | unannounced / estimated 2027 | P2 |
| C3-14 | EU evaluation capacity before high-risk date | European Commission / JTC 21 | 2027 call; 2027-12-02 obligations | mixed: expected / statutory | P2 |

---

## C3-01

- **candidate_id:** C3-01
- **domain:** Interactive reasoning / agent benchmark scoring methodology
- **working_title:** Does ARC-AGI-3's RHAE scoring have the limited outlier influence it claims, and should ARC-AGI-4 inherit it?
- **contested_question:** Does RHAE's squared action ratio, level weighting, and completion cap produce stable efficiency rankings, or are its scores and ranks hypersensitive to small action-count perturbations despite the documentation's "limited outlier influence" claim?
- **current_belief_or_dispute:** ARC Prize docs say RHAE heavily penalizes brute force while the human median and caps give "limited outlier influence" and reward consistent performance. That is an organizer claim, not an independently verified robustness property. The 2026 recap says ARC-AGI-3 scores "measure how efficiently agents complete levels relative to human players"; the next generation is aimed at open-ended invention and is targeted for Q1 2027.
- **named_deciding_body:** ARC Prize Foundation
- **decision:** Final task/scoring design for ARC-AGI-4, including whether RHAE or a successor efficiency metric is used and how uncertainty is reported.
- **decision_date:** Q1 2027 launch target
- **date_confidence:** scheduled target, not binding
- **decision_clock_primary_source:**
  - title: ARC-AGI FAQs, question 03; and ARC Prize 2026 Results & Analysis
  - url: https://arcprize.org/faqs ; https://arcprize.org/blog/arc-prize-2026-results-analysis
  - publication_date: FAQ accessed 2026-12-20; recap published 2026-12-04
  - relevant_evidence: FAQ says "We're targeting a Q1 2027 release" for ARC-AGI-4. Recap says the Foundation is "working to formalize" open-ended invention and "our aim is to launch it in Q1 2027."
- **primary_sources_read:**
  - ARC Prize, Scoring Methodology, https://docs.arcprize.org/theory/scoring.md, accessed 2026-12-20: defines RHAE as `(human baseline / agent actions)^2`, capped at 115% per completed level; level weights are level numbers; game score capped by weighted fraction of levels completed; final score averages games.
  - ARC Prize, ARC-AGI FAQs, https://arcprize.org/faqs, accessed 2026-12-20: Q1 2027 target; distinguishes Standard and provider-adapter harnesses.
  - ARC Prize, 2026 Results & Analysis, https://arcprize.org/blog/arc-prize-2026-results-analysis, 2026-12-04: Tufa Labs won ARC-AGI-3 at 72.56%; scores are efficiency-relative-to-humans; ARC-AGI-4 Q1 2027 aim.
  - ARC Prize, `arc-agi-3-benchmarking`, https://github.com/arcprize/arc-agi-3-benchmarking, accessed 2026-12-20: public harness code; README says both harnesses use same games, actions, limits, and scoring; scorecards can be saved and browsed.
  - ARC Prize leaderboard, https://arcprize.org/leaderboard, accessed 2026-12-20: offers graph/table downloads and CSV; distinguishes Standard and Adapter views.
- **closest_existing_work:** ARC Prize's own scoring documentation and results analysis. I located no independent sensitivity or reliability audit of RHAE. This absence is based on searches and reading the official docs, not a formal literature review.
- **priority_and_novelty_assessment:** **P0, high novelty and unusually hard clock.** RHAE is new, consequential, and mathematically explicit. Its squared ratio and discontinuous completion cap are exactly the kind of scoring choices that benefit from pre-deployment stress testing. A critique before ARC-AGI-4 is more useful than a retrospective after rankings proliferate.
- **proposed_new_result:** Implement RHAE exactly. Recompute public model scorecards at level and game granularity. Then run pre-registered perturbation experiments: change each agent action count by ±1 action, ±5%, and ±10% (bounded below by human baseline), bootstrap over games and levels, and compare RHAE with unsquared efficiency, log-ratio efficiency, and completion-only scoring. Report (a) score elasticity by distance from baseline, (b) frequency of top-10 rank reversals, (c) maximum single-game influence, and (d) how often a 115% level cap or weighted-completion cap binds. A rank-reversal frequency of at least 10% among near-tied pairs under ±1 action perturbations is a suggested pre-registered instability threshold. Prediction, speculative: the metric is discontinuous at level completion and more sensitive than the docs imply.
- **decision_changed:** If unstable, ARC Prize can publish RHAE sensitivity bands, avoid treating small leaderboard gaps as meaningful, and consider a continuous or less convex efficiency transform for ARC-AGI-4. If stable, the docs' robustness claim gains independent support.
- **data_and_inputs:** Scoring spec; public game engine/games; public leaderboard CSV and model scorecards/replays; optional archived 2026 Kaggle solution writeups. No private tasks are needed for formula stress testing, though population-level claims need representative public scorecards.
- **cpu_feasibility:** High. Pure Python/NumPy or Rust; all work is arithmetic, bootstrap, and parsing. Public game execution is optional and CPU-only. Exact model-scorecard availability may require API login, so begin with CSV and published replays.
- **estimated_cpu_hours:** 24-40
- **main_risks:** Public scorecards may be less complete than private evaluation; perturbations can violate within-game correlation across levels; ARC-AGI-4 may use a different scoring construct, limiting direct policy uptake; the 115% cap may rarely bind.
- **falsification_tests:** If rankings are unchanged under all plausible perturbations, single-game influence is low, and binding caps do not affect close pairs, the instability hypothesis fails. If the public scorecards are too sparse for rank resampling, downgrade to a formula-only Monte Carlo and label it as such.
- **plausible_citing_communities:**
  - Benchmark and agent-eval designers: reusable stress test for efficiency metrics.
  - Evaluation statisticians / metascience: case study in score sensitivity and rank uncertainty.
  - Reinforcement-learning and tool-agent researchers: how objective shape changes reported capability.
  - AI policy and procurement analysts: caution against overreading small benchmark gaps.
- **gate_status guesses:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** None. Kill only if scorecards cannot be obtained and no archived public replays are available for empirical ranking analysis.
- **next_action:** Download the leaderboard CSV and one complete scorecard; implement RHAE in a standalone notebook; verify exact reproduction of two published scores before any perturbation.

## C3-02

- **candidate_id:** C3-02
- **domain:** Frontier mathematics evaluation / dynamic benchmark contamination
- **working_title:** FrontierMath Erdos: scoring a benchmark while its unsolved problems are being solved
- **contested_question:** When 26 of 68 initially open problems are solved within four months, does a fixed denominator still measure model capability, or does cutoff-dependent removal of solved problems create a moving target whose scores and trends are not comparable?
- **current_belief_or_dispute:** Epoch says all 68 problems were open at creation in August 2026 and 26 had been solved by its 2026-12-16 update. It says future models with later cutoffs can have solved-before-cutoff problems filtered out and all models compared on the remaining smaller set. Epoch does not present that filtering as a finalized scoring policy. The tension is between contamination control and a shrinking, non-random panel: problems solved early are likely the easiest, so filtering can make later models look weaker while changing the construct.
- **named_deciding_body:** Epoch AI
- **decision:** Whether and how to filter solved problems by model cutoff, replace or retire them, reset the benchmark, or report multiple denominators in official FrontierMath Erdos scores.
- **decision_date:** Rolling updates; next public update expected in weeks rather than a year
- **date_confidence:** estimated from a manually updated page that changed on 2026-12-16
- **decision_clock_primary_source:**
  - title: FrontierMath Erdos
  - url: https://epoch.ai/benchmarks/frontiermath-erdos
  - publication_date: benchmark page citation says 2026-09; page last updated 2026-12-16
  - relevant_evidence: "All 68 problems ... were open when we created the benchmark in August 2026. Since then, 26 of them have been solved." Under Data contamination: resolved proofs may enter pretraining; "conjectures resolved before a model's training cutoff can be filtered out, and all models compared on the remaining smaller set."
- **primary_sources_read:**
  - Epoch AI, FrontierMath Erdos, https://epoch.ai/benchmarks/frontiermath-erdos, last updated 2026-12-16: 68 initial problems, 26 solved; one official attempt per model per problem, $300 and 72 hours; separates benchmark runs, other Epoch attempts, and outside solutions; includes Lean proofs and transcripts for many attempts.
  - Epoch AI, FrontierMath program page, https://epoch.ai/frontiermath, accessed 2026-12-20: Erdos is curated from problems open as of August 2026, formalized in Lean; separates Tiers 1-4, Open Problems, and Erdos.
- **closest_existing_work:** Epoch's page already records the dynamic state and proposes filtering in principle. I did not locate an independent analysis of how alternative retirement/filtering rules alter scores, trends, or model rankings.
- **priority_and_novelty_assessment:** **P0, highest time sensitivity.** This is a live natural experiment in benchmark saturation and contamination policy. It combines math capability, dynamic evaluation, and selection bias, giving reach beyond one benchmark. Public transcripts and solve dates make a fast, credible paper possible.
- **proposed_new_result:** Build an event table of all 68 problems: date first solved, solver type (official benchmark run, other Epoch attempt, outside human/AI/human-AI), model attribution if any, and whether a Lean proof/transcript is public. Estimate cumulative solve curves and family-level hazard. Then recompute model scores under at least four denominators: all 68; problems open at each model's cutoff; problems not solved by anyone before that model's run; and a fixed replacement cohort if Epoch adds one. Report rank changes and trend distortion. Prediction, speculative: full-denominator scores will mix capability with release timing, while cutoff-filtered scores will show stronger selection effects and wider uncertainty.
- **decision_changed:** Gives Epoch a defensible choice among filtering, retirement, and replacement, and gives model developers a reason not to compare headline Erdos percentages across cutoffs without a denominator policy.
- **data_and_inputs:** Public FrontierMath Erdos table; dates and attribution labels; Lean proofs; transcripts; erdosproblems.com histories; Epoch's methodology/citation. No model calls.
- **cpu_feasibility:** High. HTML/JSON parsing, survival analysis, bootstrap, and policy simulation run comfortably on a laptop. Transcript downloads may be large but metadata is enough for the core result.
- **estimated_cpu_hours:** 20-35
- **main_risks:** Attribution is manually curated and may lag; outside human proofs are a competing cause of resolution; families are correlated; a new Epoch policy could appear before publication; the event count is still small.
- **falsification_tests:** If rankings and fitted solve trends are invariant across full, cutoff-filtered, and fixed-panel rules, the policy worry is immaterial. If most solved items are unattributed or dates unreliable, restrict claims to the verified subset and label the rest unverified.
- **plausible_citing_communities:**
  - Evaluation researchers: dynamic benchmarks and contamination policy.
  - AI capability forecasters / economists: interpreting progress on open mathematical problems.
  - Formal-methods and Lean communities: provenance and benchmark reuse.
  - Research funders and science-policy analysts: what AI contributions to open problems mean.
- **gate_status guesses:** G0 pass; G1 uncertain because no formal revision date is announced, though cadence is rapid; G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** None. Highest urgency. If Epoch publishes a complete versioned event ledger before the analysis, reuse it rather than shelving.
- **next_action:** Snapshot the 2026-12-16 page immediately, parse every solved-problem entry, and freeze a timestamped event table before the next manual update changes the baseline.

## C3-03

- **candidate_id:** C3-03
- **domain:** Agent capability measurement / time-horizon statistics
- **working_title:** Is METR's 1.65-month TH2 doubling a robust acceleration signal or eight-family composition noise?
- **contested_question:** Does the TH2-verifiable estimate of 1.65-month time-horizon doubling survive family-cluster resampling and leave-one-family-out analysis, or is the apparent acceleration driven by a few task families and a wide, already acknowledged interval?
- **current_belief_or_dispute:** METR reports 1.65 months (95% CI 0.79 to 3.99) on TH2 verifiable, faster than the combined TH1.1+TH2 rate of about 3.6 months. METR itself says the data are noisy and that acceleration is only one possible explanation. TH2 has only 36 tasks in 12 families, of which 8 families are verifiable. Public discourse often drops the caveat and cites 1.65 as a new trend.
- **named_deciding_body:** METR
- **decision:** How the next capability update and any TH3 design characterize the TH2 result: as evidence of acceleration, as inconclusive, or as a separate task-distribution trend.
- **decision_date:** Next capability update or TH revision; no date located
- **date_confidence:** estimated from METR's periodic reporting cadence
- **decision_clock_primary_source:**
  - title: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure
  - url: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
  - publication_date: 2026-11-20
  - relevant_evidence: TH2 has 36 tasks in 12 families, 8 verifiable; doubling time on TH2 verifiable is 1.65 months (95% CI 0.79-3.99); combined TH1.1+TH2 about 3.6 months; authors say "Our data is noisy" and list other explanations.
- **primary_sources_read:**
  - METR capability update above, 2026-11-20: TH1.1 has 222 tasks; MirrorCode 75; TH2 36 tasks/12 families; hierarchical bootstrap across families and runs; Figure 11 reports 1.65-month TH2-verifiable doubling.
  - Drew T. Nguyen and William Fithian, "On the estimation and validity of AI time horizons---a statistical look at the METR plot", https://arxiv.org/abs/2610.12466, submitted 2026-10-08: recomputes horizons on 228 tasks and 26 AIs using splines and IRT; finds nonlinear human-time conversion and recommends diagnostic plots.
- **closest_existing_work:** Nguyen and Fithian already challenge the linear-log-time assumption and provide alternative estimates. METR already uses hierarchical bootstrap and downweights families. The unoccupied niche is a targeted fragility analysis of the new TH2 1.65-month claim, especially influence of individual families and the short time window.
- **priority_and_novelty_assessment:** **P1, high salience, moderate novelty.** The question matters to capability forecasters and policy, but the obvious "wide CI" critique is already visible. The contribution must be the family-influence decomposition and a comparison of TH2 with TH1.1 on a common scale, not a generic complaint about uncertainty.
- **proposed_new_result:** Extract published figure data (the page embeds many JSON figure assets) and, if obtainable, request raw TH2 run tables. Refit the logistic time-horizon trend with hierarchical bootstrap over the 8 verifiable families; run leave-one-family-out and leave-one-model-out; report how much the log-slope changes and whether the 95% interval includes the combined-suite rate. Separately test whether TH2 difficulty ordering explains the slope through family composition. Prediction, speculative: point estimate is unstable and at least one family has large influence, but I have not computed this.
- **decision_changed:** Would tell METR which caveats must accompany TH2 in the next update and whether a larger family-balanced TH3 is needed before declaring acceleration.
- **data_and_inputs:** METR post and embedded chart JSON; TH1.1 public data; TH2 task/family metadata; raw run data if released or supplied. Raw TH2 trial tables were not clearly linked, so this is conditional.
- **cpu_feasibility:** Medium-high. Fitting and bootstrapping small tables is trivial; reconstructing data from figures is the bottleneck. If only published figure points are available, label estimates approximate and avoid false precision.
- **estimated_cpu_hours:** 24-48, depending on raw-data access
- **main_risks:** TH2 raw runs may remain private; digitization error; task-family grouping choices; 1.65 already has a very wide CI, so a null robustness result is unsurprising; concurrent work may appear.
- **falsification_tests:** If all leave-one-family-out slopes remain close to 1.65 and exclude the combined rate, the acceleration signal is robust to family composition. If no raw or machine-readable data can be obtained, shelve the empirical ranking claim and publish only a reanalysis of published estimates.
- **plausible_citing_communities:**
  - AI forecasting and capability-evaluation researchers.
  - Statisticians working on hierarchical/clustered benchmark data.
  - AI safety and governance analysts using time horizons for risk thresholds.
  - Agent benchmark builders designing long-horizon suites.
- **gate_status guesses:** G0 pass; G1 uncertain; G2 uncertain; G3 uncertain because of Nguyen-Fithian and METR's own bootstrap; G4 pass.
- **kill_or_shelve_reason:** Not killed, but do not lead with it. Shelve if TH2 run data cannot be obtained and the figure reconstruction cannot support family-level resampling.
- **next_action:** Inspect Figure 11's embedded JSON for machine-readable points and send METR a narrow data request for de-identified TH2 task-by-model outcomes.

## C3-04

- **candidate_id:** C3-04
- **domain:** Coding-agent evaluation / verifier reliability
- **working_title:** Terminal-Bench 4.1: does "all scores within the old 95% CI" establish that verifier fixes were immaterial?
- **contested_question:** Is Terminal-Bench's conclusion that the 4.1 regrade did not drastically alter scores supported by equivalence testing of paired per-agent changes, or does falling inside a wide original confidence interval merely fail to reject no change?
- **current_belief_or_dispute:** The 4.1 post reports 162 changed-score trials: 89 false negatives fixed and 45 false positives removed, with 134 changes expected from verifier edits and 28 attributed to measurement discrepancies. It says all 35 agents' updated scores remain within their original 95% CIs and concludes most hardened bugs were not rampant. Statistically, being inside an original interval is not evidence of equivalence, especially when that interval reflects sampling noise rather than verifier error. Net +44 flips can also conceal opposite-signed changes for individual agents.
- **named_deciding_body:** Terminal-Bench team / Harbor Framework
- **decision:** What v5.0 changes ship, how regrades are reported, and whether v4.1 scores remain comparable to v5.0.
- **decision_date:** v5.0 milestone is open with no due date; last updated 2026-12-17 and 52% complete
- **date_confidence:** estimated within 12 months; no due date
- **decision_clock_primary_source:**
  - title: Terminal-Bench v5.0 milestone
  - url: https://github.com/harbor-framework/terminal-bench/milestone/3
  - publication_date: accessed 2026-12-20; last updated 2026-12-17
  - relevant_evidence: "No due date", "52% complete", 167 open issues; scope includes significant task modifications, minor fixes, and new tasks.
- **primary_sources_read:**
  - Terminal-Bench, "Terminal-Bench 4.1", https://www.tbench.ai/news/terminal-bench-4-1, 2026-11-09: verifier hardening; regraded saved artifacts at $0 additional inference; 162 trials changed; 89 false negatives, 45 false positives; 134 expected, 28 measurement discrepancies; all 35 agents within original 95% CIs.
  - Harbor leaderboard, https://hub.harborframework.com/datasets/terminal-bench/terminal-bench/5?tab=leaderboard&leaderboard=4-1-0, accessed 2026-12-20: public 4.1 leaderboard page; linked trial/job pages returned HTTP 200 without authentication.
  - GitHub milestone above, accessed 2026-12-20.
- **closest_existing_work:** The 4.1 post itself and the external audits it cites by Epoch, Tokenless, and Preference Model. Those focus on reward-hack surface. I did not locate an equivalence or rank-stability analysis of the regrade.
- **priority_and_novelty_assessment:** **P1, very crisp claim, good novelty.** The empirical effect may be small, but the inferential error is important across all benchmarks that say "within CI" after changing graders. Terminal-Bench is transparent enough to quantify it.
- **proposed_new_result:** Join 4.0 and 4.1 per-agent and per-trial results. Compute paired score deltas and task-cluster bootstrap intervals; run TOST equivalence tests at pre-registered margins of 0.5 and 1.0 percentage points; report rank changes and sign heterogeneity. Separately analyze the 134 expected and 28 discrepancy trials. Prediction, speculative: aggregate changes are small, but some agent-level intervals exceed a 1 pp equivalence margin, and "within original CI" is much weaker than equivalence.
- **decision_changed:** Would force future regrade posts to report equivalence margins, paired uncertainty, and rank stability instead of interval containment. It could also change whether v5.0 treats 4.1 as a minor patch or a new leaderboard epoch.
- **data_and_inputs:** Public 4.0 and 4.1 leaderboard rows; Harbor jobs/trials; saved artifacts if downloadable; 162 changed trials named in the post; release notes.
- **cpu_feasibility:** High if trial results are public; no tasks need execution because regrading already used cached artifacts. Parsing and bootstrap are light. If raw artifacts need maintainer access, restrict to published per-agent tables.
- **estimated_cpu_hours:** 16-32
- **main_risks:** Saved artifacts may not all be public; original CIs may be cluster-adjusted differently; task changes and verifier changes are entangled; equivalence margin is a judgment call and must be pre-registered.
- **falsification_tests:** If paired 90% CIs lie within ±0.5 pp for every agent and no adjacent rank flips, the practical immateriality claim survives stronger testing. If only aggregate tables are available, label the analysis aggregate-only and avoid per-agent claims.
- **plausible_citing_communities:**
  - Agent benchmark maintainers: grader-change governance.
  - Evaluation statisticians: interval containment versus equivalence.
  - Reward-hacking and verifier-security researchers.
  - Model developers comparing scores across benchmark releases.
- **gate_status guesses:** G0 pass; G1 uncertain due to no milestone due date; G2 pass conditional on trial access; G3 pass; G4 pass.
- **kill_or_shelve_reason:** None. Strong alternate for top three if raw trial access is confirmed quickly.
- **next_action:** Fetch the two leaderboard payloads and one linked trial; test whether per-task outcomes are present. If yes, freeze the 4.0/4.1 join and pre-register equivalence margins before computing deltas.

## C3-05

- **candidate_id:** C3-05
- **domain:** Software-engineering benchmarks / contamination and saturation
- **working_title:** After OpenAI stopped reporting SWE-bench Verified, which top-model rank claims survive repository-cluster resampling?
- **contested_question:** Once 54% of Verified items no longer separate the top 25 submissions, are the remaining small score gaps robust to resampling whole repositories, or is the apparent ranking mostly noise among a handful of discriminating tasks?
- **current_belief_or_dispute:** OpenAI stopped reporting Verified on 2026-02-23, citing flawed tests and training contamination, and recommended SWE-bench Pro. The official SWE-bench site still operates Verified. An open issue reports nine tasks whose solution is reachable from the problem statement; another reports tests requiring names absent from the statement. Issue #650 applies classical test theory to 134 public submissions: 270/500 items are dead among the top 25, the 230 live items reproduce the top-25 order, and a bootstrap gives the top two only 35.9% and 33.8% probability of being truly first. Those calculations treat instances as independent and do not account for repository clustering.
- **named_deciding_body:** SWE-bench team
- **decision:** Whether to revise Verified with replacements/tie bands, designate a smaller live subset, or follow OpenAI by demoting it as a frontier metric.
- **decision_date:** Next Verified leaderboard/dataset revision; no date announced
- **date_confidence:** unannounced; estimated only as likely within 12 months given pressure
- **decision_clock_primary_source:**
  - title: SWE-bench Leaderboards and Verified page
  - url: https://www.swebench.com/ ; https://www.swebench.com/verified.html
  - publication_date: accessed 2026-12-20; site news includes May 2026 ProgramBench release
  - relevant_evidence: Verified remains an official 500-instance leaderboard and accepts submissions; May 2026 news announces ProgramBench, showing active maintenance, but no retirement or revision date for Verified is posted.
- **primary_sources_read:**
  - OpenAI, "Why SWE-bench Verified no longer measures frontier coding capabilities", https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/, 2026-02-23: audited 138/500 hard problems; at least 59.4% had material test/description issues; evidence of gold-patch reproduction/training exposure; stopped reporting and recommends Pro.
  - SWE-bench issue #650, https://github.com/SWE-bench/SWE-bench/issues/650, created 2026-08-26, closed 2026-09-07: top-25 dead-item rate 54%; eight systems tied with first; bootstrap P(truly #1) 35.9%, 33.8%, 25.5%, 2.0% for top four.
  - SWE-bench issue #669, https://github.com/SWE-bench/SWE-bench/issues/669, created 2026-09-24, open as of last update 2026-11-30: nine Verified instances expose the gold patch or its PR in `problem_statement`.
  - SWE-bench issue #744, https://github.com/SWE-bench/SWE-bench/issues/744, created 2026-12-14, open: two Verified tasks require names absent from statement and hints; says same check found 18/731 in SWE-bench Pro.
  - Official Verified page, accessed 2026-12-20: leaderboard still live; per-instance results are public through the experiments repository according to issue #650.
- **closest_existing_work:** OpenAI's audit; issue #650's CTT and instance bootstrap; the other open defect reports. The new increment is a repository-cluster and leave-one-repo-out robustness analysis, plus adjustment for the multiple adjacent comparisons.
- **priority_and_novelty_assessment:** **P1, strong data access, weaker clock.** The public per-instance matrix is ideal for solo CPU work. Novelty is moderate because #650 already performs the obvious bootstrap; repository clustering is the defensible differentiator.
- **proposed_new_result:** Reconstruct the top-25 by-instance outcome matrix. Fit item and repository-cluster bootstrap intervals for total score and pairwise gaps; leave one of the 12 repositories out at a time; report which pairwise orderings survive and the effective number of discriminating repositories. Also recompute after excluding the nine #669 leaked items and any adjudicated #744 items. Prediction, speculative: repository clustering widens intervals and the number of statistically distinguishable adjacent pairs is very small.
- **decision_changed:** Supports a tie-band leaderboard, repository-balanced reporting, or retirement of Verified as a frontier discriminator; also gives model developers a defensible reason to stop citing tiny differences.
- **data_and_inputs:** Public `swe-bench/experiments` per-instance results, `resolved_by_repo.json`, dataset metadata, OpenAI examples, issue lists.
- **cpu_feasibility:** Very high. A few megabytes of JSON/CSV and ordinary bootstrap, under 16 GB RAM. No containers or model calls required for the core analysis.
- **estimated_cpu_hours:** 8-16
- **main_risks:** Issue #650 is a community analysis, not maintainer endorsement; cluster bootstrap with only 12 repositories has low resolution; submissions differ in harness quality; excluding audited items can look like cherry-picking unless pre-registered.
- **falsification_tests:** If repository-cluster intervals are nearly identical to instance intervals and pairwise gaps remain ordered under leave-one-repo-out, the clustering critique adds little. If the experiments data cannot be joined reliably, shelve rather than approximate.
- **plausible_citing_communities:**
  - Software-engineering agent researchers.
  - Benchmark statisticians / metascience.
  - Model developers and safety-eval teams choosing coding metrics.
  - Software-engineering practitioners interpreting coding-agent claims.
- **gate_status guesses:** G0 pass; G1 uncertain; G2 pass; G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Not killed. Shelve the policy angle if SWE-bench announces a replacement before the analysis; the statistical result would still be a useful retrospective.
- **next_action:** Download the public experiment result files and verify exact reproduction of the top-25 counts in issue #650 before adding repository labels.

## C3-06

- **candidate_id:** C3-06
- **domain:** Expert-knowledge benchmarks / composite-score interpretation
- **working_title:** HLE-Diamond: does one overall score hide a reasoning-knowledge dissociation?
- **contested_question:** Is HLE-Diamond's single 1,000-question leaderboard a valid summary when its two 500-question partitions produce different gaps and potentially different top-model conclusions?
- **current_belief_or_dispute:** CAIS and Scale released HLE-Diamond on 2026-09-22 as a cleaned 1,000-question migration path from HLE, exactly 500 reasoning and 500 knowledge questions. The headline ranks Claude Fable 5.2 at 74.3%, then GPT-6.3 Astra at 66.3% and Gemini 4 Neon at 65.2%. On reasoning alone the top three are much closer (79.4%, 77.2%, 76.4%), while the knowledge gaps are larger (69.2%, 55.4%, 54.0%). A fixed 50/50 aggregate may be defensible, but a single overall rank obscures that the leader's margin is partition-dependent.
- **named_deciding_body:** Center for AI Safety (CAIS) and Scale AI
- **decision:** Whether the next HLE leaderboard promotes overall Diamond score, partition-specific scores, or a prespecified composite; when Diamond replaces original HLE as the default.
- **decision_date:** Next HLE/Diamond board revision; no date announced
- **date_confidence:** estimated within 12 months; release already occurred and migration is described as ongoing
- **decision_clock_primary_source:**
  - title: Introducing HLE-Diamond
  - url: https://lastexam.ai/blog/hle-diamond
  - publication_date: 2026-09-22
  - relevant_evidence: "HLE-Diamond consists of 1,000 questions", "500 reasoning and 500 knowledge"; described as a seamless migration path once frontier models hit the original HLE noise ceiling.
- **primary_sources_read:**
  - CAIS and Scale AI, HLE-Diamond announcement above, 2026-09-22: overall, reasoning, knowledge, token-use, and tools/no-tools tables; all headline closed-book runs reasoning high, 128k output cap.
  - Humanity's Last Exam home, https://lastexam.ai/, accessed 2026-12-20: news list confirms HLE-Diamond release 2026-09-22; original HLE published in Nature 2026-01-28.
  - Hugging Face dataset metadata, https://huggingface.co/datasets/cais/hle-diamond, accessed 2026-12-20: dataset is `gated: auto`, last modified 2026-09-24; no public response-level model outcome file was visible in the repository listing.
- **closest_existing_work:** Original HLE paper (arXiv:2501.14249; Nature 649, 1139-1146) and the HLE-Diamond announcement. I located no independent partition-heterogeneity or rank-uncertainty audit of Diamond.
- **priority_and_novelty_assessment:** **P1, high salience, low compute.** The analysis is simple, but the result is timely and directly actionable for how media and developers quote HLE-Diamond. Novelty is moderate: partition scores are already published, so the contribution must be formal uncertainty and rank-reversal analysis, not merely noticing the tables differ.
- **proposed_new_result:** From aggregate partition scores, compute independent Wilson intervals for each model-partition cell and Newcombe intervals for overall-minus-partition gaps. If per-question outcomes can be obtained under the dataset gate, replace these with paired McNemar/permutation tests and item-cluster bootstrap. Test (a) whether the top two reasoning gap is distinguishable from zero, (b) whether the Fable-over-Astra overall gap is significantly larger on knowledge than reasoning, and (c) whether top-k sets differ by partition. Prediction, speculative: the reasoning top-two gap is not clearly resolved, while the leader's overall advantage is concentrated in knowledge.
- **decision_changed:** Encourages dual reporting of reasoning and knowledge, explicit uncertainty bands, and avoiding claims that a model leads "expert reasoning" from the combined score.
- **data_and_inputs:** Public tables and dataset card; gated question metadata; response-level outcomes only if released. Aggregate analysis needs no download.
- **cpu_feasibility:** High for aggregate intervals, under 1 CPU-hour. Paired analysis is also trivial computationally but conditional on gated data and outcome logs. Without response logs, do not claim a paired test.
- **estimated_cpu_hours:** 6-12, plus waiting for data access
- **main_risks:** Gated dataset; no response logs visible; independent-proportion intervals are conservative under paired model evaluation; 500/500 balance may be a deliberate design choice; multiple model comparisons require correction.
- **falsification_tests:** If paired tests on released outcomes show both reasoning and knowledge gaps are large and rankings identical, the dissociation critique is weak. If only aggregate tables are available, frame the result as a reporting/power audit, not a paired significance claim.
- **plausible_citing_communities:**
  - LLM benchmark maintainers and evaluators.
  - Science-of-evaluation and psychometrics researchers.
  - AI newsrooms and analysts interpreting expert-level claims.
  - Reasoning and knowledge-tracing researchers.
- **gate_status guesses:** G0 pass; G1 uncertain; G2 pass for aggregate analysis, uncertain for paired analysis; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Not killed. Keep scoped to public aggregates if gated response data never arrives.
- **next_action:** Encode the published overall/reasoning/knowledge table, reproduce all displayed percentages to rounding, and pre-register the gap contrasts before seeking response-level data.

## C3-07

- **candidate_id:** C3-07
- **domain:** Computer-use agents / long-horizon evaluation / partial credit
- **working_title:** OSWorld 2.0: is the 20.6% binary headline a stable ranking or a low-power summary of a 54.8% partial-credit distribution?
- **contested_question:** With only 108 long-horizon tasks, does OSWorld 2.0's primary binary-completion metric reliably separate leading agents, and does it rank them the same way as the checkpoint-based partial score?
- **current_belief_or_dispute:** OSWorld 2.0 reports Claude Opus 4.8 at 20.6% binary completion and 54.8% partial score, with GPT-5.5 near 13-14% binary. The authors deliberately make binary completion primary while reporting partial reward. Each task has multiple scoring checkpoints. A binary proportion over 108 tasks has a roughly 3.9 pp binomial standard error at p=0.206 before design effects, so small apparent leads need paired task-level analysis. Binary success and partial progress may also be different constructs.
- **named_deciding_body:** OSWorld team, XLANG Lab / University of Hong Kong and collaborators
- **decision:** Whether future OSWorld 2.x leaderboards keep binary completion as sole primary, report both with uncertainty, or change checkpoint weighting.
- **decision_date:** Next leaderboard/version update; no date announced
- **date_confidence:** estimated from active maintenance; v2 released 2026-06-26
- **decision_clock_primary_source:**
  - title: OSWorld 2.0 project page and paper
  - url: https://osworld-v2.xlang.ai/ ; https://arxiv.org/abs/2606.29537
  - publication_date: arXiv v1 2026-06-28, v2 2026-07-13; legacy site announced availability 2026-06-26
  - relevant_evidence: 108 tasks; primary binary completion at 500 steps; Claude Opus 4.8 20.6% binary and 54.8% partial; leaderboard and data links are live.
- **primary_sources_read:**
  - OSWorld 2.0 site, https://osworld-v2.xlang.ai/, accessed 2026-12-20: 108 tasks, median human time about 1.6 hours, 27.25 average scoring checkpoints, separate safety reports, interactive leaderboard; public code/data links.
  - OSWorld 2.0 paper, https://arxiv.org/abs/2606.29537, v1 2026-06-28: abstract reports 20.6% binary and 54.8% partial for Claude Opus 4.8; GPT-5.5 near 13%; 36 authors; 68 pages.
  - Old OSWorld site, https://os-world.github.io/, accessed 2026-12-20: notice dated 2026-06-26 says OSWorld 2.0 is available.
  - Public data link, https://huggingface.co/datasets/xlangai/osworld_v2_tasks, and code link, https://github.com/xlang-ai/OSWorld-V2, referenced by project site.
- **closest_existing_work:** The OSWorld 2.0 paper and leaderboard already report both metrics and challenge phenomena. I located no independent task-bootstrap rank-stability or metric-agreement analysis.
- **priority_and_novelty_assessment:** **P1, strong fresh benchmark, moderate novelty.** It is less mature than ARC or Terminal-Bench, but exactly the stage where scoring-method feedback is useful. The 108-task sample makes uncertainty a first-order issue, not a nitpick.
- **proposed_new_result:** Obtain per-task binary and partial outcomes for all leaderboard models. Compute paired task bootstrap intervals for top-k gaps, Kendall tau and top-k set overlap between binary and partial rankings, and the minimum detectable gap at 80% power. Decompose partial credit by checkpoint to see whether a few high-weight checkpoints dominate. Test robustness to excluding any one task family. Prediction, speculative: binary and partial agree broadly at the top but disagree in the middle, and several adjacent binary ranks are unresolved.
- **decision_changed:** Could justify reporting a binary-plus-partial uncertainty band, a prespecified partial-credit secondary ranking, or a larger v2.1 task set before small score gaps are treated as real.
- **data_and_inputs:** Public task set, leaderboard per-task results if exposed, model trajectory artifacts, checkpoint definitions and weights, task domain/challenge tags.
- **cpu_feasibility:** High for per-task outcome tables and checkpoint metadata. Raw trajectories may be many gigabytes, so do not download them unless needed. Statistical work fits easily in 16 GB.
- **estimated_cpu_hours:** 16-28
- **main_risks:** Per-task outcomes may need extraction from public artifacts or maintainer request; checkpoint scores can be correlated within task; binary and partial may intentionally answer different questions; leaderboard changes during study.
- **falsification_tests:** If binary and partial rankings have near-perfect agreement and all adjacent top-10 paired intervals exclude zero, the ranking-instability concern is weak. If per-task outcomes cannot be obtained, restrict to analytic power calculations and mark empirical claims untested.
- **plausible_citing_communities:**
  - Computer-use and GUI-agent researchers.
  - Evaluation methodologists studying partial credit and composite endpoints.
  - HCI and human-workflow researchers.
  - Enterprise AI procurement analysts.
- **gate_status guesses:** G0 pass; G1 uncertain; G2 pass conditional on per-task outcomes; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Not killed. Lower priority than ARC-AGI because the organizer has not signalled a pending scoring change.
- **next_action:** Inspect the public task/leaderboard repository for a machine-readable per-task outcome table; if absent, request it before downloading full trajectories.

## C3-08

- **candidate_id:** C3-08
- **domain:** Agent Arena / longitudinal leaderboard methodology / anchoring
- **working_title:** Does anchoring Agent Arena index scores to established models keep them comparable or manufacture drift for newly added models?
- **contested_question:** Under Arena's anchored factorial index and its new day-effects adjustment, how large is release-to-release score drift and rank instability for models observed on only a few days, compared with raw or fully recomputed scores?
- **current_belief_or_dispute:** Arena says scores are anchored to established models so a model's score does not fall merely because the field average changes. On 2026-12-17 it also changed day adjustment: models are compared with how others performed on the same day, adjusted for competitor strength. Arena concedes the change matters more for newly added models because their sessions span few days. These are reasonable design choices, but anchoring and day adjustment can trade absolute stability for comparability across release cohorts. The open code and data make the tradeoff measurable.
- **named_deciding_body:** Arena (formerly LMArena)
- **decision:** Next Agent Arena Index methodology refresh: retain anchoring and day adjustment, revise them, or add uncertainty/drift disclosures.
- **decision_date:** Next leaderboard refresh; no fixed date
- **date_confidence:** estimated, very high cadence: methodology changed 2026-11-18 and 2026-12-17
- **decision_clock_primary_source:**
  - title: Leaderboard Changelog, entries for 2026-11-18 and 2026-12-17
  - url: https://arena.ai/company/leaderboard-changelog
  - publication_date: entries dated 2026-11-18 and 2026-12-17
  - relevant_evidence: Anchoring introduced 2026-11-18. Day-adjusted comparisons introduced 2026-12-17; Arena says the change has a small effect on long-running models but newly added models see a bigger shift because their sessions come from few days.
- **primary_sources_read:**
  - Arena Team, "Agent Arena Paper and Data Release", https://arena.ai/blog/agent-arena-paper, 2026-12-18: paper, Agent Arena 10k with 10,000 sessions/32 models/16 labs, Alignment dataset, updated `arena-rank`; released-data leaderboard correlates 0.86 with production board across 26 common models.
  - arXiv:2612.27331, https://arxiv.org/abs/2612.27331, submitted 2026-12-16: randomized trial; factorial regression estimates model/harness effects; competitive pressure findings; code and 10,000 traces released.
  - `arena-rank` README, https://github.com/Arena-OSS/arena-rank, accessed 2026-12-20: `agent_index` fits factorial regression with day effects and penalized interactions; session-clustered CIs; `previous=earlier_board` anchors a computation; provides `release_observations` example on released outcomes and sessions.
  - Hugging Face API, https://huggingface.co/datasets/lmarena-ai/agent-arena-10k, accessed 2026-12-20: ungated, CC-BY-4.0, last modified 2026-12-17; outcomes parquet about 0.9 MB, sessions about 1.2 GB across eight files.
  - Changelog above, 2026-11-18 and 2026-12-17 entries.
- **closest_existing_work:** Arena's paper, package, and changelog. They introduce the estimator and report production/release correlation. I located no independent leave-one-day-out or anchored-versus-unanchored drift decomposition.
- **priority_and_novelty_assessment:** **P0, best reproducibility-to-impact ratio.** This is a rare case where a major leaderboard ships code, rich data, and clustered uncertainty alongside fast methodology change. A solo researcher can produce a concrete methodological result in weeks. Novelty is high relative to public artifacts, though Arena's own statisticians could run the same analysis quickly.
- **proposed_new_result:** Using the released 10k outcomes/sessions and pinned `arena-rank`, construct weekly pseudo-releases. For each split, compute (a) fully raw scores, (b) scores anchored to a fixed earlier board, and (c) production-style day-adjusted scores. Quantify drift per model, rank reversals, and CI coverage across splits; run leave-one-day-out and restrict to models with only 1-3 observed days. Decompose drift into anchor change, day effects, and model/harness mix. Prediction, speculative: long-running models are stable, while sparse-day models can move several index points or multiple ranks, and some apparent release-to-release gains are methodology artifacts.
- **decision_changed:** Provides an empirical basis for reporting drift bands, minimum-day thresholds, or dual anchored/unadjusted views for new Agent Arena entries.
- **data_and_inputs:** Agent Arena 10k outcomes and sessions; `arena-rank` at a pinned commit; production leaderboard snapshots; paper methodology. The Alignment dataset is not required.
- **cpu_feasibility:** High. Outcomes are tiny; session metadata is about 1.2 GB, well within disk and RAM if processed column-wise. Regression fits are modest; no GPU. Eight cores suffice for parallel weekly resamples.
- **estimated_cpu_hours:** 24-40
- **main_risks:** Observational day effects may reflect user/task mix rather than model changes; production may use data beyond the 10k release; the released sample's 0.86 correlation means it is not the full board; software and production methodology may change again mid-study.
- **falsification_tests:** If anchored, unanchored, and day-adjusted weekly boards produce nearly identical scores and ranks for sparse-day models, the comparability concern fails. If released data cannot support the same estimator due missing fields, report that as a reproducibility finding rather than forcing a reanalysis.
- **plausible_citing_communities:**
  - Evaluation statisticians and causal-inference researchers.
  - Agent-economics and AI-productivity researchers.
  - Leaderboard maintainers across ML and online experimentation.
  - Open-source reproducibility and benchmark-audit communities.
  - AI industry analysts using leaderboard rankings.
- **gate_status guesses:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** None. Strongest execution-ready candidate. Only shelve if pinned code fails to run on released data and Arena declines clarification.
- **next_action:** Pin the `arena-rank` commit and data revision, load outcomes plus only required session columns, reproduce Arena's reported 10k leaderboard, then freeze weekly pseudo-release splits.

## C3-09

- **candidate_id:** C3-09
- **domain:** Composite model indices / longitudinal progress claims
- **working_title:** Artificial Analysis Intelligence Index: how much model "progress" from October to December 2026 is basket and judge churn?
- **contested_question:** When the Intelligence Index changes benchmarks, weights, judges, and anchors several times in one quarter, how much of the apparent score gain and rank change is capability progress versus index-version change?
- **current_belief_or_dispute:** Artificial Analysis currently publishes Intelligence Index v5.1 with nine evaluations and four equally weighted categories. Its version history shows v5.0, v5.0.1, v5.0.2, and v5.1 in roughly October-December 2026. These changed constituent benchmarks, weights, repeat counts, grading agents, and judge panels. Version notes openly say some underlying scores are not directly comparable, but the headline index remains widely quoted as a longitudinal capability measure. The organizer's claim that the index is a useful synthesis does not quantify how much of a short-run trend is version churn.
- **named_deciding_body:** Artificial Analysis
- **decision:** Composition and weighting of the next v5.x or v6 index, and whether to publish a fixed-basket bridge series across versions.
- **decision_date:** Next index revision; no fixed date
- **date_confidence:** estimated, very high cadence: four version changes in about one quarter
- **decision_clock_primary_source:**
  - title: Artificial Analysis Intelligence Benchmarking Methodology, v5.1 and Version History
  - url: https://artificialanalysis.ai/methodology/intelligence-benchmarking
  - publication_date: page accessed 2026-12-20; v5.1 listed "December 2026 to current"
  - relevant_evidence: v5.1 replaced CritPt v2 with FrontierPhysics, upgraded AutomationBench and GDP.pdf. v5.0 removed several benchmarks, added others, rebalanced to 25% per category. v5.0.2 replaced Terminal-Bench 4.0 with 4.1 and changed FrontierCode grading; v5.0.1 regraded CritPt.
- **primary_sources_read:**
  - Artificial Analysis methodology above, accessed 2026-12-20: current v5.1; nine evaluations; category weights 25% each; extensive per-benchmark scoring details; version history with dates and changes.
  - Artificial Analysis leaderboard, https://artificialanalysis.ai/leaderboards/models, accessed 2026-12-20: current public scores, e.g. Claude Fable 5.2 max 62, GPT-6.3 Astra max 61, Gemini 4 Neon xhigh 59, with lower models tied at 55 and 43.
- **closest_existing_work:** Artificial Analysis's own version history. It transparently lists changes but does not present a counterfactual fixed-basket series isolating churn from model improvement. Academic work on LLM leaderboard dynamics exists, but I did not locate a specific Intelligence Index bridge analysis.
- **priority_and_novelty_assessment:** **P1, very current and policy-relevant, moderate novelty.** The result is straightforward but useful: many analysts compare scores across months. The main challenge is obtaining per-benchmark scores at old versions; if unavailable, the study becomes a reproducibility critique rather than a full counterfactual.
- **proposed_new_result:** Snapshot current per-benchmark scores for all models. Reconstruct v5.1 exactly from published weights. For models present across v4.3.x, v5.0, v5.0.2, and v5.1, compute actual reported deltas and counterfactual fixed-basket deltas holding benchmark set, weights, and judge version constant. Decompose score change into constituent performance, weights, and newly added/removed tests. Report top-10 rank flips and whether "new top model" claims survive a common basket. Prediction, speculative: a nontrivial fraction of short-run point gains is composition, and several adjacent top ranks flip.
- **decision_changed:** Supports publishing a bridge/fixed-basket series, version watermarks on trend charts, and caution when attributing quarterly gains to model capability alone.
- **data_and_inputs:** Current and archived leaderboard pages, per-benchmark scores, methodology version history, release dates, any downloadable JSON/CSV. Archived pages may require web archive or manual snapshots.
- **cpu_feasibility:** High computationally. Main effort is data archaeology and exact weighted-average reproduction. No model access.
- **estimated_cpu_hours:** 12-24
- **main_risks:** Historical per-benchmark scores may not be archived; v4.3 and v5 baskets may be too different to bridge; leaderboard is live and can change; unweighted reconstructed totals may differ from proprietary internal aggregation.
- **falsification_tests:** If fixed-basket and actual deltas agree within rounding for all overlapping models, churn does not explain short-run gains. If historical component scores are unavailable, label counterfactual impossible from public data and downgrade to a version-comparability audit.
- **plausible_citing_communities:**
  - AI industry and investment analysts.
  - Model evaluation researchers and metascientists.
  - Science-policy and forecasting groups tracking capability trends.
  - Benchmark and composite-index designers.
- **gate_status guesses:** G0 pass; G1 pass; G2 pass conditional on archived component scores; G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Not killed. Strong if old component tables are recoverable; otherwise shorten to a reproducibility note.
- **next_action:** Save the current v5.1 leaderboard and component tables today, then test whether the published weighted formula reproduces at least three model totals exactly before seeking archived versions.

## C3-10

- **candidate_id:** C3-10
- **domain:** Contamination-resistant agent benchmark / reproducibility
- **working_title:** LiveBench 2.0: can an independent researcher reproduce a "contamination-free" leaderboard whose tasks and judges are not fully public?
- **contested_question:** Does LiveBench 2.0's private-task design actually provide reproducible public scores, given that key graders require proprietary model APIs and a score-moving harness bug was fixed two weeks after launch?
- **current_belief_or_dispute:** LiveBench 2.0 launched 2026-12-01 as an agent benchmark with private scored task sets, public harness/sandbox/graders, and one example per category. The README calls public tasks contaminated and says the organizers run every model themselves. Design and research grading require Gemini and Anthropic API keys; the design grader uses vision votes and strict review. On 2026-12-16 the changelog fixed server-side context editing that removed more context than intended for Anthropic adaptive-thinking models on long tasks, explicitly a score-moving change. The scientific norm of independent reproduction is in tension with private tasks plus external judges.
- **named_deciding_body:** LiveBench maintainers
- **decision:** How to version/regrade 2.0 scores after score-moving fixes and what artifacts to release for independent verification.
- **decision_date:** Next score-moving release/regrade; no date announced
- **date_confidence:** estimated, high cadence: launch 2026-12-01, score-moving fix 2026-12-16
- **decision_clock_primary_source:**
  - title: LiveBench changelog and repository README
  - url: https://github.com/LiveBench/LiveBench/blob/main/changelog.md ; https://github.com/LiveBench/LiveBench
  - publication_date: entries dated 2026-12-01 and 2026-12-16
  - relevant_evidence: 2.0 launch with private scored sets; 2026-12-16 changes "can move a score" include a context-editing bug on long tasks; README says scored task sets are not in the repository and publishing a number requires release tag, image digest, and task set.
- **primary_sources_read:**
  - LiveBench changelog, raw URL https://raw.githubusercontent.com/LiveBench/LiveBench/main/changelog.md, accessed 2026-12-20: launch and 2026-12-16 entries as above.
  - LiveBench GitHub README, https://github.com/LiveBench/LiveBench, accessed 2026-12-20: agent sandbox design; seven categories; private scored sets; design grader needs Gemini and Anthropic keys; result rows record harness commit and image; tests can run with a scripted fake model.
  - LiveBench site, https://livebench.ai/, accessed 2026-12-20: title and description identify LiveBench 2.0 as a long-horizon agent benchmark; app is JavaScript-rendered.
- **closest_existing_work:** Maintainers' changelog and reproducibility instructions. I located no independent audit of whether public leaderboard rows were regraded after the 2026-12-16 fix or how many categories depend on non-pinned external judges.
- **priority_and_novelty_assessment:** **P2, timely but constrained.** The bug is fresh and specific. However, the strongest question about actual score magnitude cannot be answered CPU-only because private tasks and judge APIs are unavailable. The defensible paper is a reproducibility/versioning audit, not a new leaderboard estimate.
- **proposed_new_result:** Pin a repository commit, statically trace every category's scoring path, and classify deterministic-local versus proprietary-API-judge versus search-dependent components. Parse public leaderboard result manifests for harness commit, image digest, and date. Determine whether Anthropic adaptive-thinking entries were produced before or after the 2026-12-16 fix and whether the board discloses regrade status. Prediction, speculative: several headline categories cannot be independently recomputed from public artifacts, and at least some early rows predate the score-moving fix.
- **decision_changed:** Supports publishing per-row version provenance, regrading affected entries, archiving judge prompts/model versions, or releasing delayed audit tasks for independent verification.
- **data_and_inputs:** Git history, harness and judge code, changelog, public leaderboard result metadata, sandbox image manifest. No API calls needed for static audit.
- **cpu_feasibility:** Medium. Static analysis and metadata joins are easy. End-to-end reproduction of design/research scores is infeasible without API keys and private tasks; do not pretend the fake-model test validates real judges.
- **estimated_cpu_hours:** 12-24 for audit only
- **main_risks:** Leaderboard may be JS-heavy with hidden data; maintainers may have already regraded; a score-moving code fix does not prove material score changes; private tasks are a defensible anti-contamination choice; audit may be seen as process criticism rather than decisive science.
- **falsification_tests:** If every public row is pinned to post-fix commits and independent scripts reproduce deterministic categories from public artifacts, the reproducibility concern is largely answered. If no row-level metadata is accessible, state that limitation and shelve empirical claims.
- **plausible_citing_communities:**
  - Reproducibility and open-science researchers.
  - LLM-as-judge reliability researchers.
  - Agent benchmark designers balancing contamination and auditability.
  - Research-integrity and evaluation-policy groups.
- **gate_status guesses:** G0 pass; G1 pass; G2 uncertain, audit only; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Do not prioritize over data-complete candidates. Shelve if goal is a quantitative score reanalysis rather than a reproducibility audit.
- **next_action:** Clone only the public repository into an isolated scratch area outside deliverables, inspect the 2026-12-16 diff, and check whether the live board exposes per-row harness commits.

## C3-11

- **candidate_id:** C3-11
- **domain:** Tool-agent evaluation / benchmark version migration / pass^k reliability
- **working_title:** tau-bench 2.0 says 1.x scores are incomparable; are old scores still being presented as current?
- **contested_question:** Does the public tau-bench site clearly separate incomparable 1.x and 2.0 scores, or do homepage rankings mix pre-v2 results with a new benchmark whose tasks, prompts, and judges changed?
- **current_belief_or_dispute:** The v2.0.0 release on 2026-10-19 warns that 2.0 scores are not comparable with 1.x: English retail and telecom each replaced 50 tasks, prompts changed, the text user simulator gained a persona, communication checks moved from substring matching to a semantic LLM judge, and the NL-assertion judge changed from gpt-4.1 to gpt-5.4-mini. It says to re-run rather than compare. Yet the taubench.com homepage still displays a tau2-bench Text podium with Qwen3.5-397B-A17B at 87.9%, Gemini 3.0 Pro at 85.4%, and Claude Opus 4.5 at 85.3%, all models released before v2.0. The release note and presentation therefore appear in tension.
- **named_deciding_body:** Sierra / tau-bench maintainers
- **decision:** How the live leaderboard migrates to v2.0: rerun all models, archive 1.x behind a version tab, or label old scores historical.
- **decision_date:** Next leaderboard migration/refresh; no fixed date
- **date_confidence:** estimated; repository commits were active through 2026-12-18 and v2.0 shipped 2026-10-19
- **decision_clock_primary_source:**
  - title: tau-bench 2.0.0 release
  - url: https://github.com/sierra-research/tau2-bench/releases/tag/v2.0.0
  - publication_date: release date stated as 2026-10-19; GitHub shows released 2026-10-20 00:28
  - relevant_evidence: "Scores are not comparable with 1.x"; "Re-run rather than compare 1.x results with 2.0 numbers"; lists changed tasks, prompts, lookups, and judges.
- **primary_sources_read:**
  - Release above, 2026-10-19/20: frozen task sets; text-v1 900 calls at one trial; voice-v2 900; warning not to compare 1.x and 2.0.
  - Repository README, https://github.com/sierra-research/tau2-bench, accessed 2026-12-20: v2 changes; communication checks use semantic LLM judge; NL-assertion judge is gpt-5.4-mini-2026-03-17; English 2.0 runs not input-identical to v1.0.1.
  - tau-bench home, https://taubench.com/, accessed 2026-12-20: homepage still shows tau2-bench Text podium with pre-v2 models and scores; also links tau3 Banking/Voice and evolution timeline.
  - Leaderboard page, https://taubench.com/leaderboard, accessed 2026-12-20: default displayed tau3-Banking table with per-model Pass@1 and submission links; not a version-neutral archive.
  - Repository commits, https://github.com/sierra-research/tau2-bench/commits/main, accessed 2026-12-20: leaderboard submissions still merged 2026-12-17/18.
- **closest_existing_work:** The v2.0 release warning and README. I located no systematic audit mapping every public displayed score to its benchmark version or checking whether models with only 1.x results remain on a current-looking podium.
- **priority_and_novelty_assessment:** **P1, highly concrete and cheap.** This is a classic benchmark-version hygiene problem with an unusually explicit organizer warning that makes the expected separation norm unambiguous. It is less novel academically than statistical candidates, but a short reproducible audit could be cited by leaderboard maintainers.
- **proposed_new_result:** Snapshot homepage and leaderboard HTML/JSON. Classify every score by benchmark name, task manifest, judge version, and model release date using submission files. Reproduce Pass^k exactly from public per-task results where available. Quantify how many displayed scores can only be 1.x and how many models have genuine 2.0 reruns. Compare score deltas for models with both versions. Prediction, speculative: the homepage podium is entirely pre-v2 and several entries lack version labels adjacent to the number.
- **decision_changed:** Prompts a version selector, archive banner, or temporary removal of old podium until reruns are complete; also tests whether reported pass^k declines are task/judge changes rather than capability changes.
- **data_and_inputs:** Release tags, README, submission JSON and trajectories, public site snapshots, model release dates, task manifests.
- **cpu_feasibility:** High for metadata and exact pass^k recomputation from public submission records. No simulated users or model calls needed. If per-task outcomes are absent, restrict to version/provenance classification.
- **estimated_cpu_hours:** 10-20
- **main_risks:** Homepage may be redesigned or dynamically versioned; v1 podium could be intentional historical content; scores may come from private held-out runs without per-task public outcomes; maintainers may already be migrating.
- **falsification_tests:** If every homepage score is labelled v1 or is backed by a v2 run, the mixing concern fails. If public files lack sufficient version metadata, report missing provenance rather than inferring it from release dates alone.
- **plausible_citing_communities:**
  - Tool-use and customer-service agent researchers.
  - Benchmark reproducibility and leaderboard-governance groups.
  - LLM-as-judge researchers: effect of judge/model changes on pass^k.
  - Enterprise buyers comparing agent reliability.
- **gate_status guesses:** G0 pass; G1 pass; G2 pass conditional on submission artifacts; G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Not killed. Best used as a fast audit or as a second case study in a broader benchmark-versioning paper.
- **next_action:** Save the current homepage HTML and parse the v2.0 submission schema; verify whether the displayed Qwen3.5 score maps to a 1.x run and whether any v2 rerun exists.

## C3-12

- **candidate_id:** C3-12
- **domain:** Agent safety evaluation / LLM-as-judge / over-refusal tradeoff
- **working_title:** Arena Safety Leaderboard: how much can a harmful-compliance ranking without false-refusal controls or released judge labels support?
- **contested_question:** Does Arena's Safety Leaderboard Preview establish a trustworthy model-safety ordering, or is it a provisional harm-only screen whose single-LLM-judge outcomes and missing benign over-refusal controls leave the ranking underdetermined?
- **current_belief_or_dispute:** Arena launched the preview on 2026-12-03 with 735 harmful checkpoints drawn from 180,000 sessions, five offline replays per model, and an LLM judge. It reports 15.0% overall significant compliance, Inkling 2 Small lowest at 3.65%, and MiniMax M3.1 Flash highest at 44.18%. The page gives 95% bootstrap intervals resampling requests and rank ranges, which is methodologically strong. It also explicitly says it does not test false refusals on adjacent benign topics, calls that necessary to understand safety-helpfulness, and makes it a priority for the next release. Judge identity, agreement statistics, and per-request labels were not located. On 2026-12-14 the changelog says the preview expanded to 39 models.
- **named_deciding_body:** Arena
- **decision:** Next Safety Leaderboard release: add benign over-refusal controls, disclose judge/validation details, extend to proprietary models, and eventually merge into Alignment Index.
- **decision_date:** Next release; described as priority, no date
- **date_confidence:** estimated near term; explicit next-release priority
- **decision_clock_primary_source:**
  - title: Arena Safety Leaderboard Preview
  - url: https://arena.ai/blog/safety-leaderboard-preview
  - publication_date: 2026-12-03 (related-article listing); accessed 2026-12-20
  - relevant_evidence: "Evaluating false refusals alongside harmful compliance is necessary ... and is a priority in our next release." "Proprietary model analysis is coming." Page also says over time the Safety Leaderboard will merge into Alignment Index.
- **primary_sources_read:**
  - Arena Safety Leaderboard Preview above: 735 checkpoints; five replays; single LLM judge against written principles; overall 15.0%; 3.65% lowest; 44.18% highest; five-attempt any-compliance 28.8%; intervals are 95% bootstrap resampling requests.
  - Embedded `LB_ROWS` in that page's HTML, accessed 2026-12-20: 15 model rows with rate, lo, hi, rank range, and Comply@5. Examples: Inkling 2 Small 3.65 [2.69,4.74], Comply@5 9.8; Kimi K3.1 Pro 8.36 [6.85,9.97], rank range 2-4; MiniMax M3.1 Flash 44.18 [41.41,47.01].
  - Arena changelog, https://arena.ai/company/leaderboard-changelog, entry 2026-12-14: preview extended to 39 models, 17 closed and 22 open-weight.
- **closest_existing_work:** Arena's preview already uses request-cluster bootstrap and rank ranges. The missing pieces are judge validation and the complementary benign-control task; Arena itself acknowledges the latter.
- **priority_and_novelty_assessment:** **P2, excellent topic but weaker CPU decisiveness.** A reviewer-style analysis can sharpen what the published numbers do and do not identify, but without raw judged outcomes or judge access the solo researcher cannot run the decisive inter-judge reliability test. It is a watchlist candidate unless raw replay labels are released.
- **proposed_new_result:** Limited public-data result: reconstruct per-model rates and intervals from `LB_ROWS`; derive the implied within-request correlation from single-run compliance and Comply@5 under an exchangeable Bernoulli model; show how many effective independent requests the five-replay design provides; and map how many adjacent rank pairs are already unresolved by Arena's own intervals. Then publish a preregistered judge-reliability protocol for the next release: paired benign controls, blinded multi-judge labels, agreement statistics, and sensitivity of ranks to excluding ambiguous categories. Prediction, speculative: five replays add far less information than 5x nominal sample size, but Arena's request bootstrap already accounts for this, so the main new value is the over-refusal/reliability protocol.
- **decision_changed:** Encourages releasing judge labels or at least judge identities and agreement, and prevents harm-only rankings from being presented as full safety rankings before benign controls exist.
- **data_and_inputs:** Public blog tables and embedded rows; changelog; Agent Arena Alignment dataset is related but is not the 735-request replay dataset. Raw safety replay outcomes were not located.
- **cpu_feasibility:** Low for the decisive question. Aggregate arithmetic and power analysis are trivial, but judge reliability and actual false-refusal tradeoffs require new model runs or raw traces and are not CPU-only under the mission constraint.
- **estimated_cpu_hours:** 6-12 for aggregate/protocol work only
- **main_risks:** Raw labels not public; single-judge identity unknown; offline replay lacks follow-up turns; harmful categories are deliberately unambiguous so false-refusal concern may be small; Arena's own intervals may already make uncertainty clear.
- **falsification_tests:** If raw judged labels are released, test inter-judge or judge-vs-human agreement and whether adding benign controls changes top-ranked models. If agreement is high and no model in the top group over-refuses, the provisional ranking is validated. Absent raw data, shelve empirical claims.
- **plausible_citing_communities:**
  - AI safety and alignment evaluation researchers.
  - LLM-as-judge reliability and psychometrics researchers.
  - Agent-governance and enterprise-risk teams.
  - Policy analysts studying safety-helpfulness tradeoffs.
- **gate_status guesses:** G0 pass; G1 pass; G2 fail for the decisive test, uncertain for aggregate audit; G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Shelve unless Arena releases replay-level judgments or announces an open judge-validation artifact. Keep as a monitoring target because the next-release commitment is explicit.
- **next_action:** Check the next Safety Leaderboard release and dataset links weekly; if raw labels appear, pivot immediately to blinded judge-reliability and benign-control analysis.

## C3-13

- **candidate_id:** C3-13
- **domain:** AI evaluation standards / statistical reporting practice
- **working_title:** NIST AI 800-2: will the final automated-benchmark standard require cluster-aware uncertainty for agent trials?
- **contested_question:** Does NIST's draft statistical practice adequately cover correlated repeated agent trials and shared task families, or can an evaluator comply with the draft while reporting anti-conservative uncertainty that changes model-comparison conclusions?
- **current_belief_or_dispute:** NIST AI 800-2 initial public draft (January 2026) is a voluntary best-practices document for automated benchmark evaluations. Practice 3.1 is substantively strong: define analysis in advance, model assumptions, report uncertainty, separate completion-sampling and item-sampling variation, disclose unquantified sources, and use paired tests. But its worked uncertainty decomposition discusses nondeterministic completions and hypothetical item sampling, not explicitly the shared-family or repeated-run dependence that dominates agent benchmarks. NIST AI 800-3 (February 2026) already advances GLMMs and distinguishes benchmark accuracy from generalized accuracy on GPQA-Diamond, BBH, and Global-MMLU Lite. The unresolved question is whether final 800-2 will operationalize those lessons for multi-run agent systems.
- **named_deciding_body:** NIST Center for AI Standards and Innovation (CAISI), with ITL collaborators
- **decision:** Final publication and text of NIST AI 800-2, including whether Practice 3.1 is revised to require cluster-aware analysis for repeated trials/task families.
- **decision_date:** Final publication expected in 2027; no final date announced
- **date_confidence:** estimated, unannounced; comments closed 2026-03-31 and no final located as of 2026-12-20
- **decision_clock_primary_source:**
  - title: Towards Best Practices for Automated Benchmark Evaluations
  - url: https://www.nist.gov/news-events/news/2026/01/towards-best-practices-automated-benchmark-evaluations
  - publication_date: 2026-01-30, updated 2026-02-10
  - relevant_evidence: CAISI requested comment on initial public draft NIST AI 800-2 through 2026-03-31; describes preliminary best practices for language models and AI agent systems; does not give a final-publication date.
- **primary_sources_read:**
  - NIST news above, accessed 2026-12-20: scope, audience, comment deadline, three sections including analysis/reporting; no final date.
  - NIST AI 800-2 ipd, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf, January 2026: Practice 3.1 text; uncertainty sources include model completion sampling and item superpopulation sampling; paired differences with appropriate standard error; assumptions must be reported.
  - NIST news, "New Report: Expanding the AI Evaluation Toolbox with Statistical Models", https://www.nist.gov/news-events/news/2026/02/new-report-expanding-ai-evaluation-toolbox-statistical-models, 2026-02-19: NIST AI 800-3 uses GLMMs on 22 models and three benchmarks; distinguishes benchmark accuracy from generalized accuracy; notes some model pairs differ significantly on one but not the other.
  - NIST search results, https://www.nist.gov/search?s=AI%20800-2, accessed 2026-12-20: returned draft announcement and related 800-3 material; no final 800-2 located. This is a search-based absence, not proof no final exists elsewhere.
- **closest_existing_work:** NIST AI 800-2 draft and NIST AI 800-3. The latter substantially occupies the generic "use hierarchical/GLMM uncertainty" space, so a new paper must be specific to correlated agent trials and the final standard's operational wording.
- **priority_and_novelty_assessment:** **P2, policy impact high, novelty moderate, clock soft.** Standards adoption creates citation reach across labs and regulators. But 800-3 already supplies the core statistical argument, and final 800-2 timing is uncertain. Best framed as an empirical stress test supporting a narrow standards comment, not a broad methodological first.
- **proposed_new_result:** Operationalize Practice 3.1 into a reporting rubric and score a preregistered sample of 2026 public evaluation reports/system cards. Then take one agent benchmark with public trial data (preferably Terminal-Bench) and compare naive run-level intervals with task/family-cluster intervals and paired differences. Report how often a substantive model-gap verdict changes. Deliver a concrete proposed sentence for final 800-2 requiring identification of dependence units and cluster-aware uncertainty when repeated runs share tasks/families. Prediction, speculative: many reports satisfy "report a CI" but few disclose dependence or cluster-adjust agent trials.
- **decision_changed:** Could influence final 800-2 wording and procurement/evaluator checklists; gives standards readers an empirical example of why generic uncertainty language is insufficient.
- **data_and_inputs:** NIST draft/final documents, NIST 800-3, public system cards and benchmark reports, one public agent trial dataset.
- **cpu_feasibility:** High. PDF/text coding, rubric scoring, and ordinary bootstrap/GLMM on one public trial table. No GPU or proprietary models. Human coding burden and inter-rater reliability are the main costs.
- **estimated_cpu_hours:** 30-50
- **main_risks:** Final may publish before analysis; NIST may already consider draft sufficient; standards text is voluntary and high-level; coding system cards is subjective; generic contribution overlaps 800-3 and Nguyen-Fithian.
- **falsification_tests:** If final 800-2 explicitly requires dependence-aware resampling for repeated agent runs, the proposed gap is closed. If cluster and naive intervals produce the same gap verdicts in the sampled reports, the practical stakes are low.
- **plausible_citing_communities:**
  - AI assurance, conformity assessment, and standards communities.
  - Government procurement and third-party evaluation labs.
  - Evaluation statisticians and agent-benchmark maintainers.
  - AI governance and regulatory-policy researchers.
- **gate_status guesses:** G0 pass; G1 uncertain; G2 pass; G3 uncertain because of NIST 800-3; G4 pass.
- **kill_or_shelve_reason:** Do not prioritize until a final or revision draft appears. Shelve if final text already mandates dependence-aware uncertainty.
- **next_action:** Monitor NIST AI 800-2 publication and the CAISI updates page; meanwhile run the Terminal-Bench cluster-versus-naive example as a standalone note.

## C3-14

- **candidate_id:** C3-14
- **domain:** AI Act standards / public evaluation capacity / regulatory measurement
- **working_title:** Can the EU's 2027 evaluation-capacity call and AI standards be operational before high-risk obligations apply on 2027-12-02?
- **contested_question:** Will the European Commission and CEN-CENELEC JTC 21 have operational independent evaluation capacity and harmonised accuracy and robustness standards before high-risk AI obligations apply on 2027-12-02, or will providers face an evaluation-standard gap?
- **current_belief_or_dispute:** The Commission's official AI Act page says it will launch a call to increase EU evaluation capacity before models are placed on the market, expected operational by 2027. It also records the AI Omnibus delays: Annex III high-risk rules apply from 2027-12-02 and Annex I embedded-product rules from 2028-08-02. The standardisation page says JTC 21 is developing standards in ten areas including accuracy and robustness, but describes prEN 18286 as the first harmonised standard to enter public enquiry, a quality-management-system standard. No final harmonised accuracy and robustness benchmark standard was located on these pages. The policy bet is that the extension gives standards time; whether the evaluation-specific pieces will be ready is unresolved.
- **named_deciding_body:** European Commission (AI Office, DG CONNECT) and CEN-CENELEC JTC 21
- **decision:** Launch and operationalise the EU AI evaluation-capacity call; advance accuracy and robustness standards to citation in the Official Journal before the high-risk deadline.
- **decision_date:** Evaluation call expected operational by 2027; Annex III high-risk obligations apply 2027-12-02
- **date_confidence:** mixed: 2027 call is a stated expectation; 2027-12-02 is the official current application date
- **decision_clock_primary_source:**
  - title: AI Act, application timeline and evaluation-capacity announcement
  - url: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
  - publication_date: last update 2026-11-27
  - relevant_evidence: "The Commission will launch a call to increase EU evaluation capacity of AI models ... Expected to be operational by 2027"; Annex III high-risk rules extended to 2027-12-02; Annex I to 2028-08-02; Omnibus entered into force 2026-07-27.
- **primary_sources_read:**
  - European Commission, AI Act page above, accessed 2026-12-20: GPAI rules applied 2025-08-02; AI Office enforcement from 2026-08-02; high-risk dates; evaluation-capacity call expected operational 2027.
  - European Commission, "Standardisation of AI under the AI Act", https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation, last update 2026-11-25: JTC 21 developing standards in ten areas including accuracy and robustness; prEN 18286 quality management standard entered public enquiry 2025-10-30; Commission assesses standards before Official Journal citation.
  - European Commission, GPAI Code of Practice, https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai, last update 2026-12-07: voluntary compliance tool and signatory governance context. Used only as background, not as a claimed evaluation standard.
- **closest_existing_work:** Official Commission timelines and the JTC 21 standardisation page. Think tanks track the AI Act, but I did not locate a specific public, item-by-item critical-path audit connecting evaluation-capacity operational status to the accuracy and robustness standards needed for the 2027-12-02 deadline.
- **priority_and_novelty_assessment:** **P2, high policy relevance, modest computational novelty.** This is document and timeline analysis rather than a numerical reanalysis. It can be decisive for policy audiences if narrowly framed, but it is not a CPU benchmark experiment.
- **proposed_new_result:** Build a dated evidence table for each of the ten requested standard areas: working group, document number, status (preliminary, draft, enquiry, vote, published, cited), and next milestone from official CEN and Commission sources. Separately track the evaluation-capacity call from announcement through award to operational capability. Compare critical-path dates with 2027-12-02 and flag which high-risk accuracy and robustness requirements lack a cited harmonised standard. Prediction, speculative: the QMS standard is furthest advanced while performance-evaluation standards remain behind; the 2027 call is not yet documented as operational.
- **decision_changed:** Gives policymakers and compliance teams an early warning of areas where no harmonised standard may be available, and a baseline for assessing whether the Commission 2027 evaluation call closes the gap.
- **data_and_inputs:** Commission pages, AI Omnibus final text, JTC 21 work programme and draft status pages, Official Journal decisions, call documents. No proprietary data.
- **cpu_feasibility:** High. Web and document collection plus structured coding, under 16 GB RAM. It is legal-policy research, not a heavy computation; a second coder is advisable.
- **estimated_cpu_hours:** 20-35
- **main_risks:** CEN work items may not be public in detail; status can change quickly; page wording can be ambiguous; I am not a lawyer and this is not legal advice; standards are voluntary and providers may use alternative frameworks; no quantitative decisive test in the benchmark sense.
- **falsification_tests:** If JTC 21 has already adopted or cited harmonised standards covering accuracy and robustness, or the Commission publishes an operational evaluation-capacity mechanism before analysis, the gap claim is weakened. If status data are unavailable, downgrade to a timeline brief with explicit unknowns.
- **plausible_citing_communities:**
  - EU AI Act compliance and standards researchers.
  - Third-party evaluators and conformity-assessment bodies.
  - AI governance think tanks and regulatory-policy analysts.
  - Model providers preparing high-risk technical documentation.
- **gate_status guesses:** G0 pass; G1 pass for the statutory date, uncertain for the evaluation call; G2 pass as document audit, fail as numerical experiment; G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Do not prioritize for a computation-first mission. Keep as a policy companion if the portfolio wants one standards-clock candidate.
- **next_action:** Build the ten-area standards tracker from official sources only; contact CEN-CENELEC or the AI Office for missing work-item status rather than inferring progress from silence.

---

## Final scouting judgment

- **Advance first:** C3-01, C3-02, C3-08.
- **Advance next, subject to quick data checks:** C3-04, C3-03, C3-07, C3-09, C3-11.
- **Useful but secondary:** C3-05, C3-06, C3-13.
- **Audit-only or watchlist:** C3-10, C3-12, C3-14.
- No candidate requires a GPU, frontier weights, or a frontier API for its core proposed analysis. The main non-compute constraints are gated or unreleased data (C3-03, C3-06, C3-12), private task sets (C3-10), and document-coding subjectivity (C3-13, C3-14).
