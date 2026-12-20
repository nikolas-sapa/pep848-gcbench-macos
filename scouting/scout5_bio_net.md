# Scout 5: Bio-AI, distributed systems/networking, public-science data integrity

Scouting date: 2026-12-20 UTC. Work dir: `/Users/nikolassapalidis/Documents/Codex/2026-12-20/new-chat-2/work/research/2026-12-20-live-clock/scouting/`.

Constraint: solo independent researcher, CPU-only (8-core Apple Silicon, 16 GB RAM, ~60 GB disk, Python/C/Rust, no GPU, <= $20 cloud), weeks not months.

Verification: primary pages, PDFs and APIs fetched 2026-12-20 unless noted. Dates in `decision_date` are `confirmed` only when a primary source states the date or clock; inferred dates are `estimated`; unscheduled items are `speculative` or `unverified`. No claim below predicts the outcome of the deciding body.

Working gate definitions (prompt names gates but does not define them):
- G0: domain fit + concrete contested claim.
- G1: named deciding body + decision expected by 2027-12-20 with primary-source clock.
- G2: CPU-only decisive test fits 8 cores/16 GB/60 GB/<= $20.
- G3: public data sufficient, or realistically obtainable without wet lab/GPU.
- G4: distinct new result with >=3 plausible citing communities and no obvious scoop.

## Top 3 strongest candidates

1. **C5-01 Troriluzole FDA advisory, external-control statistics.** Hard confirmed date 2027-02-08, named regulator, explicit numerical conflict between FDA CRL and sponsor prespecified-analysis claim. CPU statistical audit is natural; main risk is patient-level data access.
2. **C5-04 Virtual Cell Challenge 2026/2027, cross-cell reference transfer vs cell-line-specific prediction.** Fresh public result, explicit unresolved claim, open metrics code and data, CPU reanalysis can produce the missing no-learning baseline and decomposition before the next challenge. Clock is season-level (summer 2027), not a single day.
3. **C5-07 BBRv3 IETF fairness/coexistence.** Clear standards clock (draft expires 2027-05-06; CCWG publication milestone), explicit draft claim of Reno/CUBIC coexistence, conflicting 2025-2026 measurements, reproducible CPU emulation and namespaces.

Honourable mentions: C5-03 CASP17 ligand generalization (fresh results, strong CPU test, estimated 2027 assessment publication), C5-09 ASPA verification (IESG clock and public BGP replay).

## Shortlist

| ID | Working title | Deciding body | Clock | Confidence |
|---|---|---|---|---|
| C5-01 | Troriluzole external-control/SAP dispute | FDA PCNS advisory committee | 2027-02-08 | confirmed |
| C5-02 | SVCv4 ACMG/AMP/CAP/ClinGen variant rules | ACMG/AMP/CAP/ClinGen SVI | 2027, exact date unannounced | estimated |
| C5-03 | CASP17 ligand generalization vs memorization | CASP17 assessors / Proteins special issue | 2027, special issue | estimated |
| C5-04 | VCC 2026 cross-cell averaging vs virtual cell | Arc Institute VCC / NVIDIA | summer 2027 next challenge | season confirmed; exact date estimated |
| C5-05 | Pfam 39 / InterPro 111 expansion quality | InterPro/Pfam consortium | 2027 next release cycle | estimated |
| C5-06 | UniProt pruning and dark-proteome discoverability | UniProt consortium | 2027 next release cycle | estimated |
| C5-07 | BBRv3 coexistence/fairness | IETF CCWG / IESG | by 2027-05-06 expiry | expiry confirmed; publication estimated |
| C5-08 | NTPv5 reference-ID loop detection and mixed-version safety | IETF NTP WG / IESG | Dec 2027 milestone | milestone confirmed; RFC estimated |
| C5-09 | ASPA route-leak verification under partial deployment | IETF SIDROPS WG / IESG | by 2027-06-20 expiry | expiry confirmed; publication estimated |
| C5-10 | L4S Classic-ECN guidance vs BBRv3-induced Prague starvation | IETF TSVWG / IESG | 2027-03-31 milestone | milestone confirmed; publication estimated |
| C5-11 | Post-quantum DNSSEC: MTL-ML-DSA deployability | IETF DNSOP WG / IESG | IETF 128, 2027-03-06 to 03-12 | meeting confirmed; decision estimated |
| C5-12 | EPIC non-model metazoan promoter generalization | EPIC organizers/consortium | closes 2026-12-31; results 2027 | close confirmed; results estimated |
| C5-13 | Anthropic x Adaptyv LLM protein-design hit rates | Anthropic + Adaptyv | results after 2026-11-09; 2027 | close confirmed; publication estimated |

---

## C5-01: Troriluzole FDA external-control/SAP dispute

- **candidate_id:** C5-01
- **domain:** regulatory biostatistics / real-world evidence / clinical trial integrity
- **working_title:** Does Study 206-RWE provide substantial evidence for troriluzole in spinocerebellar ataxia once baseline progression and unmeasured confounding are controlled?
- **contested_question:** Can the external-control treatment effect in Study 206-RWE survive the FDA baseline-progression and unmeasured-confounding audit, or is the apparent 50-70% slowing an artifact of comparing non-comparable natural-history controls?
- **current_belief_or_dispute:** FDA 2025-11-04 complete response letter says Study 206-RWE is not an adequate and well-controlled investigation under 21 CFR 314.126: propensity matching did not address baseline supportive treatments, comorbidities, geographic factors; E-values as low as 1.1-1.3; matching that included 1-year progression rates made the Year 3 effect nonsignificant (p=0.3849); 12 of 18 CRC-SCA natural-history sites overlapped the 21 US Study 206 sites, creating selection/expectation-bias risk. Biohaven 2025-11-04 response says Study 206-RWE hit its prespecified primary and eight consecutive secondary endpoints, used two independent third-party external controls, and that FDA reviewed and incorporated comments on the SAP/protocol. FDA has scheduled an advisory committee for 2027-02-08.
- **named_deciding_body:** FDA Peripheral and Central Nervous System Drugs Advisory Committee (nonbinding vote), then FDA review division (final action).
- **decision:** advisory committee vote on whether Study 206-RWE and supporting data establish effectiveness of troriluzole for SCA; final FDA approval decision follows.
- **decision_date:** 2027-02-08 (advisory meeting). Final FDA action date not verified/scheduled.
- **date_confidence:** confirmed for advisory meeting.
- **decision_clock_primary_source:** {title: "February 8, 2027 | Peripheral and Central Nervous System Drugs Advisory Committee Meeting Announcement - 02/08/2027", url: "https://www.fda.gov/advisory-committees/advisory-committee-calendar/february-8-2027-peripheral-and-central-nervous-system-drugs-advisory-committee-meeting-announcement", publication_date: "2026-12-16 (FDA page content current as of; published_time meta 2026-12-16)", relevant_evidence: "FDA page states meeting date 2027-02-08, 8:30 a.m.-4:00 p.m. ET, and agenda: NDA 210862 troriluzole oral capsules, Biohaven Ltd., for treatment of spinocerebellar ataxia."}
- **primary_sources_read:**
  - {citation: "FDA, Complete Response Letter, NDA 210862 (troriluzole), 2025-11-04", url: "https://download.open.fda.gov/crl/CRL_NDA210862_20251104.pdf", date: "2025-11-04 (date in filename; PDF text starts at page 2)", what_it_establishes: "FDA says substantial evidence not established; Study 206-RWE not adequate/well-controlled; gives E-values 1.1-1.3, Year 3 p=0.3849 after matching on 1-year progression, site overlap, expectation bias."}
  - {citation: "Federal Register notice, Peripheral and Central Nervous System Drugs Advisory Committee; Notice of Meeting; NDA 210862 for Troriluzole Oral Capsules", url: "https://www.federalregister.gov/documents/2026/12/15/2026-25515/peripheral-and-central-nervous-system-drugs-advisory-committee-notice-of-meeting-establishment-of-a", date: "2026-12-15", what_it_establishes: "Official Federal Register notice for the 2027-02-08 meeting; retrieved via Federal Register API metadata (direct page returned access challenge)."}
  - {citation: "Biohaven, FDA Issues Complete Response Letter for Biohaven VYGLXIA (troriluzole) New Drug Application for Spinocerebellar Ataxia", url: "https://ir.biohaven.com/news-releases/news-release-details/fda-issues-complete-response-letter-biohavens-vyglxia", date: "2025-11-04T20:06:35-0500", what_it_establishes: "Sponsor opposing account: prespecified primary and eight secondary endpoints significant; two independent external controls; FDA commented on SAP/protocol; FDA CRL cited potential bias, design flaws, lack of pre-specification and unmeasured confounding."}
- **closest_existing_work:** FDA CRL quantitative bias analysis (E-values, 1-year progression sensitivity), Biohaven regulatory submissions and external-control methodological literature on propensity-matched natural-history controls. No independent public reanalysis located.
- **priority_and_novelty_assessment:** High priority, high regulatory novelty. A pre-advisory independent audit with explicit sensitivity thresholds could be cited in public comments and would be overtaken by the 2027-02-08 vote and later FDA action.
- **proposed_new_result:** Reconstruct the matched external-control contrast from public summaries and briefing tables, reproduce the 1-year-progression-adjusted sensitivity analysis, compute E-values and tipping points for unmeasured confounding, and test whether the claimed effect is robust to plausible site-overlap and baseline-trajectory biases. Deliverable: reproducibility package and short decision memo mapping each FDA objection to a quantitative sensitivity bound.
- **decision_changed:** Whether the advisory committee treats 206-RWE as substantial evidence; if effect collapses under defensible baseline adjustment, supports rejection/no-approval; if robust, weakens FDA confounding objection.
- **data_and_inputs:** FDA CRL; FDA advisory briefing materials expected no later than 2 business days before 2027-02-08; Biohaven press release; published CRC-SCA natural-history summaries and SAP/protocol details; ClinicalTrials.gov and NDA summaries. Individual patient data may require data-use agreement or FOIA; public summary-level audit is possible but weaker.
- **cpu_feasibility:** High for exact statistical audit, sensitivity analysis, bias simulation, and document extraction; no GPU. Main bottleneck is patient-level data access, not compute.
- **estimated_cpu_hours:** 20-60.
- **main_risks:** No public patient-level 206-RWE/CRC-SCA dataset; briefing documents may arrive days before meeting; sponsor/FDA documents may be redacted; observational confounding cannot be fully resolved from summary data.
- **falsification_tests:** If adding 1-year progression matching leaves treatment effect significant with p<0.01 and E-value >2 across prespecified sensitivity grid, FDA baseline-difference objection is weakened. If effect becomes nonsignificant under any defensible baseline-trajectory adjustment or site-overlap sensitivity, sponsor claim fails. If public briefing data are insufficient for independent reconstruction, downgrade to document-only audit.
- **plausible_citing_communities:** regulatory biostatistics/RWE methodologists; rare-disease clinical trialists (SCA/neurology); FDA advisory committee commenters and health technology assessors; meta-research/clinical trial integrity groups.
- **gate_status:** G0 pass; G1 pass; G2 pass (summary-level) / uncertain (patient-level); G3 uncertain; G4 pass.
- **kill_or_shelve_reason:** Shelve only if no patient-level or sufficient summary data appear and briefing materials do not permit quantitative audit; do not drop before 2027-02-08 because confirmed clock and high policy impact.
- **next_action:** Download FDA briefing materials as soon as posted; extract CRL tables and sensitivity analyses; pre-register a 1-2 page analysis plan with quantitative tipping-point criteria before the meeting.

---

## C5-02: SVCv4 ACMG/AMP/CAP/ClinGen variant classification rules

- **candidate_id:** C5-02
- **domain:** clinical genomics / variant interpretation / standards
- **working_title:** Will the SVCv4 semi-quantitative points system reduce variant-classification discordance without inflating benign or pathogenic reclassifications?
- **contested_question:** Does replacing the 2015 ACMG/AMP categorical rules with SVCv4 semi-quantitative points and monogenic-disease-entity framework improve reproducibility and calibration, or create new boundary and evidence-weight inconsistencies across ClinGen expert panels and clinical labs?
- **current_belief_or_dispute:** ClinGen 2026-12-04 transition policy says ACMG, AMP, CAP and ClinGen are developing SVCv4: a semi-quantitative points system, monogenic disease entity (MDE) as classification unit, and new strategies/clarifications over SVCv3 (Richards et al. 2015). SVCv4 readiness is explicitly tied to official publication of the standards manuscript plus launch of CSpecR/CSpecE and ClinGen protocols. ClinGen says all SVCv3 specifications should begin transitioning by two years post-readiness. Unresolved dispute: whether a points system plus MDE-specific specifications reduces discordance and VUS burden, or shifts disagreements to threshold/weight choices and creates implementation divergence before the final manuscript.
- **named_deciding_body:** ACMG/AMP/CAP/ClinGen Sequence Variant Interpretation (SVI) leadership and ClinGen VCEP Review Committee/Clinical Domain Working Group Oversight Committee.
- **decision:** final SVCv4 standards manuscript and point/evidence rules; ClinGen transition/readiness and VCEP specification approvals.
- **decision_date:** 2027 (estimated; exact publication date not announced as of 2026-12-20).
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {title: "ClinGen Sequence Variant Classification Version 4 (SVCv4) Transition Policies and Procedures, Version 1", url: "https://www.clinicalgenome.org/site/assets/files/15509/clingen_svcv4_transition_policy_version1.pdf", publication_date: "2026-12-04", relevant_evidence: "Document dated 2026-12-04 states ACMG/AMP/CAP/ClinGen are developing SVCv4; defines readiness as official standards publication plus CSpecR/CSpecE launch plus protocols; sets two-year post-readiness goal for beginning VCEP transitions. No publication date stated."}
- **primary_sources_read:**
  - {citation: "ClinGen SVCv4 Transition Policies and Procedures v1", url: "https://www.clinicalgenome.org/site/assets/files/15509/clingen_svcv4_transition_policy_version1.pdf", date: "2026-12-04", what_it_establishes: "Confirms SVCv4 is in development, semi-quantitative points/MDE scope, and that official manuscript publication is a readiness gate."}
  - {citation: "ClinGen Sequence Variant Interpretation Working Group page and SVCv4 policy announcement", url: "https://www.clinicalgenome.org/workinggroups/sequence-variant-interpretation/", date: "accessed 2026-12-20", what_it_establishes: "SVI page links the SVCv4 transition policy and shows VCEP specifications being drafted against forthcoming version 4 guidance."}
- **closest_existing_work:** Richards et al. 2015 ACMG/AMP standards (SVCv3); ClinGen VCEP gene-specific specifications; published inter-laboratory concordance studies; ClinGen SVI Bayesian points proposals. No independent SVCv4 reclassification audit located.
- **priority_and_novelty_assessment:** High priority, medium-high novelty. A pre-publication audit of the draft point system and a post-publication ClinVar/ClinGen reclassification study would be timely before VCEP transition. Exact manuscript timing is uncertain.
- **proposed_new_result:** Implement the published SVCv4 point calculator in Python/Rust, enumerate evidence-combination states, and map public ClinGen/ClinVar classifications with documented evidence codes into SVCv3 vs SVCv4 classes. Quantify boundary flips, VUS-to-LB/LP shifts, and panel-level discordance; test monotonicity and calibration against curated pathogenic/benign sets.
- **decision_changed:** Final SVCv4 point thresholds/evidence weights and VCEP transition guidance; if the audit finds many unjustified boundary flips, SVI may revise thresholds or require calibration before transition.
- **data_and_inputs:** ClinGen SVCv4 manuscript and CSpecR/CSpecE once public; ClinVar variant_summary and submission summaries with criteria; ClinGen Evidence Repository/VCEP classifications; public ClinGen variant curation data. Patient-level evidence not needed for rule-enumeration audit; full reclassification requires documented evidence codes.
- **cpu_feasibility:** High. Enumeration of evidence combinations is trivial; parsing ClinVar/ClinGen tables and re-scoring is CPU-light and fits RAM/disk.
- **estimated_cpu_hours:** 15-50.
- **main_risks:** SVCv4 final rules not yet public; ClinVar lacks complete structured evidence for many variants; selection bias in curated sets; panel-specific rules may not be comparable; publication could slip beyond 2027.
- **falsification_tests:** If SVCv4 reclassification audit shows <1% class flips among variants with complete evidence and >=90% concordance with expert-panel consensus, the points-system instability hypothesis is weakened. If enumeration finds contradictory evidence combinations mapping to opposite classes or >10% unexplained flips, implementation risk is confirmed.
- **plausible_citing_communities:** clinical molecular genetics/lab directors; ClinGen/VCEP curators; variant-curation software developers; regulatory/HTA genomics groups.
- **gate_status:** G0 pass; G1 uncertain (no exact date; estimated 2027); G2 pass; G3 uncertain until rules/data released; G4 pass.
- **kill_or_shelve_reason:** Shelve if final manuscript slips past 2027 or structured evidence is too sparse for meaningful reclassification; keep as watchlist until publication.
- **next_action:** Monitor ClinGen SVI/policy page and CSpecR/CSpecE launch; build a generic evidence-point enumerator that can ingest final rules immediately on publication.

---

## C5-03: CASP17 ligand generalization vs memorization

- **candidate_id:** C5-03
- **domain:** protein-ligand structure prediction / benchmark integrity
- **working_title:** Do CASP17 ligand predictions generalize to novel chemistry, or do cofolding models mainly recover poses memorized from PDB training data?
- **contested_question:** Is high CASP17 ligand pose accuracy evidence of genuine generalization to unseen protein-ligand chemistry, or largely a training-set similarity/memorization effect?
- **current_belief_or_dispute:** CASP16 ligand assessment (2025-10-04) reported template-based methods best among 30 groups (mean LDDT-PLI 0.69), while AlphaFold 3 as an automated baseline achieved mean LDDT-PLI 0.80, outscoring the best CASP16 predictor; affinity prediction remained weak (max Kendall tau 0.42 vs experimental-uncertainty ceiling ~0.73). In May 2026, Runs N’ Poses (2,600 high-resolution systems released after training cutoffs) reported that four leading all-atom cofolding methods largely memorize ligand poses from training data, hindering de novo drug design. CASP17 results went live 2026-11-29 and were presented 2026-12-01 to 12-04; ligand assessment is fresh and not yet independently stress-tested for ligand novelty.
- **named_deciding_body:** CASP17 ligand assessor (Janani Durairaj) and CASP organizers; assessment manuscripts published in a Proteins special issue.
- **decision:** CASP17 ligand assessment conclusions and published record on generalization/accuracy; influences CASP18 category design and claims about cofolding readiness.
- **decision_date:** 2027 (estimated; CASP17 assessment special issue; exact publication date not announced). CASP17 results are already live (2026-11-29).
- **date_confidence:** estimated for 2027 publication; confirmed for results/conference dates.
- **decision_clock_primary_source:** {title: "CASP17 home page, news and conference program", url: "https://predictioncenter.org/casp17/", publication_date: "results posted 2026-11-29; program PDF dated 2026-11; conference 2026-12-01 to 2026-12-04", relevant_evidence: "CASP17 news: CASP17 results are live (2026-11-29). Program PDF lists ligand assessment on Day 3. CASP page says assessments/results are published in a special issue lately PROTEINS and links CASP16 issue (2026, vol 94 issue 1). CASP17 issue date is not stated; 2027 is inferred from biennial cadence."}
- **primary_sources_read:**
  - {citation: "CASP17 Message Board: CASP17 results are live", url: "https://predictioncenter.org/news.cgi", date: "2026-11-29", what_it_establishes: "Official results release date and CASP17 program/abstract availability."}
  - {citation: "CASP17 Conference Program", url: "https://predictioncenter.org/casp17/doc/CASP17_Meeting_Program.pdf", date: "conference 2026-12-01 to 2026-12-04", what_it_establishes: "Ligand assessment by Janani Durairaj on 2026-12-03; assessor sessions and discussion."}
  - {citation: "Assessment of Pharmaceutical Protein-Ligand Pose and Affinity Predictions in CASP16", url: "https://doi.org/10.1002/prot.70061", date: "2025-10-04", what_it_establishes: "CASP16 ligand metrics, 30 groups, template best 0.69 LDDT-PLI, AlphaFold3 baseline 0.80, affinity ceiling ~0.73 and max tau 0.42."}
  - {citation: "Evaluating generalization in protein-ligand cofolding methods", url: "https://doi.org/10.1038/s41594-026-01797-5", date: "2026-05-01", what_it_establishes: "Runs N’ Poses 2,600 post-cutoff systems; four leading cofolding methods largely memorize ligand poses."}
- **closest_existing_work:** Runs N’ Poses (Nat Struct Mol Biol 2026); CASP16 ligand assessment; CASP17 official assessor analysis (not yet published); AlphaFold3/Boltz benchmark papers.
- **priority_and_novelty_assessment:** High priority, medium-high novelty. CASP17 results are days old; a ligand-novelty stratification can be produced before or alongside the 2027 special issue and would give assessors an independent check.
- **proposed_new_result:** For every CASP17 ligand target and top submitted models, compute ligand similarity to PDB ligands available before plausible training cutoffs (Tanimoto/MCS on ligand graphs), stratify LDDT-PLI and ranking by novelty, and test whether top methods outperform a docking/template baseline on low-similarity ligands. Add CASP16-vs-CASP17 comparison and a simple memorization-control analysis.
- **decision_changed:** Whether CASP17 ligand results are cited as evidence of de novo generalization or benchmark-specific performance; may change CASP18 ligand target selection (novel chemotypes) and assessor reporting.
- **data_and_inputs:** CASP17 ligand targets, results, leaderboards and submitted models via predictioncenter.org; CASP16 ligand assessment data; PDB ligand coordinates and release dates; ligand graph fingerprints (RDKit CPU). Full model archives can be large; use top-ranked models/targets.
- **cpu_feasibility:** High. Structure parsing/scoring and ligand similarity are CPU; no model inference required. Disk is main constraint; stream/download selected models.
- **estimated_cpu_hours:** 30-80.
- **main_risks:** CASP model archives huge; exact training cutoffs for commercial/open models unknown; ligand similarity metric choice; assessor may publish before independent analysis; target-level confounding by protein family.
- **falsification_tests:** If top methods maintain LDDT-PLI within 0.05 of high-similarity performance on the lowest-similarity tertile and beat baselines there, strong memorization explanation is falsified. If performance drops steeply with ligand novelty and falls to baseline on low-similarity ligands, generalization claim is falsified.
- **plausible_citing_communities:** computational structural biology/cofolding developers; medicinal chemistry/computer-aided drug design; CASP/CAMEO assessors and benchmark builders; ML memorization/data-leakage researchers.
- **gate_status:** G0 pass; G1 pass/uncertain (2027 estimated); G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if CASP17 ligand models/results are not downloadable or assessor publishes an equivalent novelty-stratified analysis first; otherwise keep active.
- **next_action:** Enumerate CASP17 ligand targets and top models; build ligand-similarity matrix against PDB and CASP16; freeze an analysis plan before reading assessor conclusions.

---

## C5-04: Virtual Cell Challenge 2026/2027: cross-cell averaging vs virtual-cell prediction

- **candidate_id:** C5-04
- **domain:** single-cell perturbation prediction / AI benchmark evaluation
- **working_title:** Do VCC 2026 winners predict cell-line-specific CRISPRi responses, or mostly a cross-cell reference average?
- **contested_question:** Does the 0.440 winning score on unseen cell lines reflect genuine cell-line-specific perturbation biology, or can a no-learning cross-cell reference-transfer baseline recover most of the score?
- **current_belief_or_dispute:** Arc Institute 2026-11-19 wrap-up reports the 2026 challenge had no training set: only unperturbed control cells per line, 300 CRISPRi knockdowns in three held-out test lines; winning CellularAI (Illumina) scored 0.440 on a scale where 0 is cell-context mean and 1 is an independent replicate. Arc states most test targets had already been knocked down in other cell lines in public data, simple carrying-over of measured responses recovers a large part of perturbation-specific signal, and all three winning teams built on reference transfer. Top ten predicted nearly identical responses across lines (cosine 0.77-0.89 vs measured 0.55; replicates 0.91-0.95); line-specific slope 0.02-0.13 vs replicate 1.02; models called far too many DEGs; field lost ground on 171 test targets absent from validation (PDS -0.025). Metrics preprint says redesigned metrics resist the shortcut solutions left open in 2025. Dispute: whether new metrics solved shortcuts or merely relocated them, and how much credit belongs to transfer vs biological prediction.
- **named_deciding_body:** Arc Institute Virtual Cell Challenge team and NVIDIA (metric/tool co-developers); competition organizers and next-challenge design.
- **decision:** VCC 2027 task/metrics, leaderboard results, and published interpretation of 2026 winners; metrics preprint/code adoption.
- **decision_date:** 2027 summer (next Challenge); exact date unannounced as of 2026-12-20. 2026 results published 2026-11-19.
- **date_confidence:** season confirmed (will return next summer), exact date estimated.
- **decision_clock_primary_source:** {title: "What we learned from the Virtual Cell Challenge 2026", url: "https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up", publication_date: "2026-11-19 (datePublished 2026-11-19T16:00:00Z)", relevant_evidence: "Page states The Virtual Cell Challenge will return next summer, reports winner 0.440, reference-transfer caveat, cross-line similarity/slope results, and new metrics."}
- **primary_sources_read:**
  - {citation: "Arc Institute, What we learned from the Virtual Cell Challenge 2026", url: "https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up", date: "2026-11-19", what_it_establishes: "Exact scores, task design, cross-line averaging caveat, DEG over-calling, new-target degradation, next-summer return."}
  - {citation: "Model evaluation metrics of Virtual Cell Challenge 2026 (preprint)", url: "https://doi.org/10.64898/2026.11.17.767214", date: "2026-11-23 (OpenAlex; preprint posted Nov 2026)", what_it_establishes: "Six cell-eval2 metrics; claims repeat of experiment scores above mean baseline and 2025 shortcuts no longer raise score."}
  - {citation: "ArcInstitute/cell-eval2", url: "https://github.com/ArcInstitute/cell-eval2", date: "accessed 2026-12-20", what_it_establishes: "Open-source Python evaluation package; GitHub description says GPU-accelerated, relevant CPU risk."}
- **closest_existing_work:** Arc 2026 wrap-up and metrics preprint; cell-eval2; 2025 VCC results; scPerturb/Perturb-seq cross-cell transfer literature. No independent no-learning baseline score located.
- **priority_and_novelty_assessment:** Very high priority, high novelty. Organizers admit the issue qualitatively but do not publish the exact no-learning baseline; computing it and a variance decomposition is a concrete independent result before VCC 2027.
- **proposed_new_result:** Reproduce cell-eval2 metrics on CPU; construct zero-learning baselines (cell-context mean, cross-cell target mean, nearest-cell-line transfer) on the 2026 test panel; compare to 0.440 and top teams; decompose per-target scores into shared vs line-specific components; test whether top teams beat the best baseline on the 171 novel targets and whether DEG over-calling drives metric gains.
- **decision_changed:** VCC 2027 scoring/task design and claims about virtual-cell generalization; if baseline is close to winner, organizers must report skill over reference transfer and redesign targets/metrics.
- **data_and_inputs:** VCC 2026 public challenge data (control cells, target lists, test/validation splits), leaderboard submissions/models if released, public perturbation atlases used by winners, cell-eval2 and metrics preprint.
- **cpu_feasibility:** Medium-high. cell-eval2 is GPU-accelerated as written; six metrics can be ported/reimplemented on CPU for selected predictions. Full 638-team archive may be large; use top entries and baselines. 16 GB RAM likely enough for pseudobulk/subset cell matrices; streaming needed.
- **estimated_cpu_hours:** 30-100.
- **main_risks:** Winning submissions may not be fully public; cell-eval2 GPU dependency; hidden test labels/licensing; baseline construction choices can be contested; organizers may publish baseline first.
- **falsification_tests:** If best no-learning transfer baseline scores within 0.03 of 0.440 or explains >70% of per-target variance, virtual-cell-specific prediction claim fails. If top models show line-specific slope >0.5 and beat baseline by >0.10 on 171 novel targets, cross-line-averaging critique is weakened.
- **plausible_citing_communities:** single-cell foundation model developers; perturbation biology/Perturb-seq labs; ML benchmark/metric design researchers; drug discovery/functional genomics groups.
- **gate_status:** G0 pass; G1 pass/uncertain (season confirmed, exact date estimated); G2 uncertain until CPU port/data verified; G3 pass/uncertain; G4 pass.
- **kill_or_shelve_reason:** Shelve if winning predictions/test labels remain non-public or CPU metric reproduction is impossible within disk; otherwise active.
- **next_action:** Inspect VCC data/download links and cell-eval2 license; port six metrics to a minimal CPU script; compute cell-context-mean and cross-cell-mean baselines first.

---

## C5-05: Pfam 39.0 / InterPro 111.0 expansion quality

- **candidate_id:** C5-05
- **domain:** protein family databases / automated functional annotation
- **working_title:** Did Pfam 39.0 23,141-family jump and InterPro 111.0 18,117 new entries add reliable functional coverage or mostly low-information automated annotations?
- **contested_question:** Are the new Pfam/InterPro families and annotations specific, experimentally supported functional units, or does expansion mainly increase coverage with uncharacterized/overbroad families that create false confidence in functional transfer?
- **current_belief_or_dispute:** Pfam 39.0 (Nov 2026) jumped from 30,134 families in 38.2 to 53,275 families, adding 23,141 families in one release; InterPro 111.0 (2026-11-05) added 18,117 entries and integrated 18,073 new Pfam methods. InterPro 2027 NAR paper reports InterPro 110.0 had 9,484 new entries over two years (total 54,922) and InterPro-N deep learning raises UniProtKB coverage over 90%. The database implicit claim is that this is a major coverage gain. Critics of generative/automated annotation argue free-text functional descriptions need reliability estimates and can be confidently wrong (In Other Words, 2026-10-20). Whether new families have specific function, experimental support, and low overlap with existing families is unresolved.
- **named_deciding_body:** InterPro/Pfam consortium (EMBL-EBI and member databases), with input from UniProt and the Pfam scientific advisory community.
- **decision:** next Pfam/InterPro release and curation policy: retain, curate, merge or retire the expanded family set; annotation-quality guidance in 2027 NAR/release notes.
- **decision_date:** 2027 next release cycle (estimated; InterPro 111.0 released 2026-11-05, next release date not announced).
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {title: "InterPro release notes 111.0 and Pfam 39.0 relnotes", url: "https://ftp.ebi.ac.uk/pub/databases/interpro/current_release/release_notes.txt", publication_date: "InterPro 111.0: 2026-11-05; Pfam 39.0: Nov 2026", relevant_evidence: "InterPro 111.0 adds 18,117 entries and updates Pfam to 39.0. Pfam relnotes show 53,275 families vs 30,134 in 38.2 (23,141 added). Next release date not published; 2027 inferred from quarterly cadence."}
- **primary_sources_read:**
  - {citation: "InterPro release notes 111.0", url: "https://ftp.ebi.ac.uk/pub/databases/interpro/current_release/release_notes.txt", date: "2026-11-05", what_it_establishes: "18,117 new InterPro entries; Pfam 39.0; 18,073 new Pfam methods; total 72,944 entries."}
  - {citation: "Pfam 39.0 relnotes", url: "https://ftp.ebi.ac.uk/pub/databases/Pfam/releases/Pfam39.0/relnotes.txt", date: "Nov 2026", what_it_establishes: "Family counts 38.2=30,134 to 39.0=53,275; 23,141 added; sequence/residue totals; source UniProtKB 2026_02."}
  - {citation: "InterPro: the protein sequence classification resource in 2027", url: "https://doi.org/10.1093/nar/gkag1114", date: "2026-11-02", what_it_establishes: "InterPro 110.0, 9,484 new entries/total 54,922, InterPro-N >90% coverage, InterProScan 6."}
  - {citation: "In Other Words: Learning When to Trust Generated Protein Function Descriptions", url: "https://doi.org/10.64898/2026.10.15.757758", date: "2026-10-20", what_it_establishes: "Generative protein function descriptions need reliability estimates; supports risk that confident free-text annotation can be wrong."}
- **closest_existing_work:** Pfam/InterPro release notes and NAR database papers; InterPro-N; Pfam prior AI/ML paper; generative protein annotation reliability work. No independent audit of Pfam 39.0/InterPro 111.0 new-entry quality located.
- **priority_and_novelty_assessment:** Medium-high priority, high novelty. The 77% one-release expansion is a natural audit target; a sampled precision/novelty audit could influence curation and user trust before the next release.
- **proposed_new_result:** Sample new Pfam 39.0/InterPro 111.0 entries; measure overlap/redundancy with pre-39.0 families, fraction with experimental/GO/EC/PDB support, fraction of unknown-function or DUF-like descriptions, and annotation precision on held-out Swiss-Prot proteins with experimental GO terms. Compare against old families and curated baseline; quantify false-positive functional transfer.
- **decision_changed:** Whether users should treat new Pfam/InterPro families as reliable functional annotations; may drive curation/merging, confidence flags, or changes to automatic annotation pipelines.
- **data_and_inputs:** InterPro/Pfam FTP flat files (XML/HMM dat, entry.list, protein2ipr), Pfam-A.hmm.dat, UniProt Swiss-Prot/TrEMBL, GOA, EC, PDB mappings, InterPro2GO. Large compressed files; sample/stream to fit disk.
- **cpu_feasibility:** High/medium. HMM/profile files and mappings are CPU; no GPU. Full InterPro/Pfam data may be tens of GB compressed; sampled audit fits 60 GB with streaming.
- **estimated_cpu_hours:** 20-60.
- **main_risks:** New families may be genuine coverage of uncharacterized dark matter, so unknown function is not necessarily a defect; functional gold standard sparse; Pfam 39.0 data huge; annotation quality judgment requires biological expertise.
- **falsification_tests:** If >=80% of sampled new families have specific non-DUF descriptions and >=70% of testable entries recover experimentally supported GO/EC terms with false-positive rate <5%, expansion-quality critique is weakened. If >50% are uncharacterized/overbroad or precision on experimental proteins <50%, quality concern is confirmed.
- **plausible_citing_communities:** protein family database curators; functional annotation/metagenomics pipelines; structural bioinformatics; machine-learning protein annotation researchers.
- **gate_status:** G0 pass; G1 uncertain (estimated next release); G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if next release is delayed beyond 2027 or if audit cannot obtain a defensible experimental gold standard; otherwise active.
- **next_action:** Download Pfam 39.0/InterPro 111.0 entry lists and compare to 38.2; build a stratified random sample of new entries with GO/PDB evidence.

---

## C5-06: UniProt pruning and dark-proteome discoverability

- **candidate_id:** C5-06
- **domain:** protein knowledgebases / metaproteomics / biodiversity data integrity
- **working_title:** Does UniProt reference-proteome pruning preserve broad taxonomic and functional inference, or silently degrade discoverability and peptide mapping for the dark proteome?
- **contested_question:** Does the 2025-2026 UniProtKB contraction maintain broad protein diversity and downstream inference, or does it materially reduce annotation context, discoverability, and peptide-to-taxon mapping for under-sampled lineages and strain variants?
- **current_belief_or_dispute:** UniProt 2027 NAR paper (2026-12-08) says its scalable reference-proteome selection workflow reduces redundancy while maintaining broad taxonomic and protein diversity; release 2026_03 has 150 million entries from 184,000 species. UniProt TrEMBL statistics show 2026_01 had 202,556,314 entries, 2026_02 fell to 149,234,636, 2026_03 rose to 149,430,635. A 2026-10-15 paper reports 125.9 million entries last in UniProtKB in 2025 now represented only in UniParc, with 58.9 million designated for removal in 2026_02, and argues discoverability, annotation context and accessibility are reduced for uncultured microorganisms, underrepresented archaea and strain-level variants. A 2026-02-25 Unipept preprint reports peptide mapping coverage fell 85.9% to 73.3% (gut) and 82.3% to 68.7% (marine) from 2025_03 to 2026_02, while dominant taxonomic profiles remained robust. Dispute: whether retained profiles are enough or coverage/annotation losses are scientifically consequential.
- **named_deciding_body:** UniProt consortium (EMBL-EBI, SIB, PIR, supported by NIH).
- **decision:** next UniProtKB release and reference-proteome selection/annotation mitigation policy; whether removed clades/strains get restoration, UniParc annotation context, or workflow warnings.
- **decision_date:** 2027 next release cycle (estimated; likely 2027_01 early 2027, exact date unannounced).
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {title: "UniProt release notes, release statistics and UniProt 2027 NAR paper", url: "https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/complete/reldate.txt", publication_date: "2026_04 release 2026-11-04; NAR paper 2026-12-08", relevant_evidence: "FTP reldate confirms 2026_04 2026-11-04; TrEMBL relstat pages show 2026_01 Jan 28, 2026_02 Jun 10, 2026_03 Sep 2; NAR 2027 paper confirms continued reference-proteome selection strategy. Next release date not published."}
- **primary_sources_read:**
  - {citation: "UniProtKB/TrEMBL release statistics 2026_01, 2026_02, 2026_03", url: "https://ftp.uniprot.org/pub/databases/uniprot/previous_releases/release-2026_02/knowledgebase/UniProtKB_TrEMBL-relstat.html", date: "2026-01-28, 2026-06-10, 2026-09-02", what_it_establishes: "Entry counts: 202,556,314; 149,234,636; 149,430,635; confirms 2026_02 drop of 53.3 million entries."}
  - {citation: "UniProt data pruning and the growing invisibility of the dark proteome", url: "https://doi.org/10.1093/nargab/lqag115", date: "2026-10-15", what_it_establishes: "125.9 million entries moved to UniParc; 58.9 million designated removal in 2026_02; discoverability/annotation-context loss for dark proteome."}
  - {citation: "Effects of UniProtKB restructuring and taxonomic database restrictions on downstream Unipept peptide-centric profiling", url: "https://doi.org/10.64898/2026.02.24.707692", date: "2026-02-25", what_it_establishes: "Peptide mapping coverage falls 12.6 points gut and 13.6 points marine; dominant taxonomic profiles robust; root assignments drop; LSU-restricted database reduces coverage further."}
  - {citation: "UniProt: the Universal Protein Knowledgebase in 2027", url: "https://doi.org/10.1093/nar/gkag1225", date: "2026-12-08", what_it_establishes: "UniProt claims scalable reference-proteome selection maintains broad taxonomic and protein diversity; 150M entries, 184k species in 2026_03."}
- **closest_existing_work:** UniProt data-pruning critique (NAR Genom Bioinform 2026); Unipept reanalysis preprint; UniProt 2027 NAR paper; earlier UniProt release notes. No independent multi-release functional annotation audit located.
- **priority_and_novelty_assessment:** High priority, high novelty. Public data, clear disagreement between diversity claim and observed coverage losses, and direct implications for metaproteomics and biodiversity. Exact next-release clock is estimated.
- **proposed_new_result:** Audit a stratified sample of accessions removed from UniProtKB between 2025_03 and 2026_04: recoverability in UniParc/UniRef, lost GO/EC/InterPro/PDB/RefSeq links, taxonomic bias, and impact on peptide mapping and functional inference. Reproduce Unipept-style coverage/root-assignment changes and test whether dominant-profile stability hides clade-specific losses.
- **decision_changed:** Whether UniProt restores or annotates removed lineages, adds warnings/version pinning, or changes reference-proteome selection; informs metaproteomics/biodiversity pipelines whether UniProtKB-only searches remain valid.
- **data_and_inputs:** UniProt FTP historical releases/statistics, UniParc, UniRef, ID mapping, GOA/InterPro/PDB cross-links; Unipept open data and two published peptide lists; NCBI taxonomy. Full releases exceed 60 GB; stream/subsample or use UniParc/UniRef.
- **cpu_feasibility:** Medium-high. Streaming parsing and mapping fits CPU/RAM/disk with sampling; full TrEMBL releases need cloud/streaming and careful disk management.
- **estimated_cpu_hours:** 40-100.
- **main_risks:** Full historical releases too large for 60 GB; UniParc lacks full annotation context; UniProt may argue UniParc recoverability is sufficient; taxonomic bias may reflect input database growth rather than pruning alone; preprint not peer-reviewed.
- **falsification_tests:** If removed accessions retain equivalent GO/EC/InterPro annotation in UniParc/UniRef and peptide mapping/functional inference changes <2% on representative datasets, pruning-harm claim is weakened. If >20% of removed entries lose all functional annotation context or clade-specific mapping drops >10 points, harm is confirmed.
- **plausible_citing_communities:** metaproteomics/microbiome researchers; biodiversity and phylogenomics; protein database curators; bioinformatics pipeline developers; research-integrity/data-reproducibility groups.
- **gate_status:** G0 pass; G1 uncertain (estimated next release); G2 pass/uncertain (disk/streaming); G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if full historical releases cannot be accessed within disk/cloud budget and no representative sample is possible; otherwise active.
- **next_action:** Download release statistics and UniParc mapping samples; define a stratified sample of removed accessions across taxa; quantify lost annotation context before attempting full reanalysis.

---

## C5-07: BBRv3 coexistence and fairness

- **candidate_id:** C5-07
- **domain:** distributed systems / Internet congestion control / IETF standards
- **working_title:** Does BBRv3 meet its IETF coexistence claim with Reno/CUBIC, or do measurements show persistent unfairness and harm to L4S flows?
- **contested_question:** Does BBRv3 explicit coexistence strategy ensure acceptable fairness with Reno/CUBIC across real bottleneck regimes, or do independent measurements show model failure and starvation of coupled L4S traffic?
- **current_belief_or_dispute:** draft-ietf-ccwg-bbr-07 (2026-11-02) specifies BBRv3 and section 5.3.3.8.1 says BBR has an explicit strategy for coexistence with Reno/CUBIC. Sarpkaya et al. (2025-05-12) evaluate steady-state/fluid models on FABRIC and report clear discrepancies with BBRv3 behavior; Abreu et al. (2025-10-25) report BBRv3 high throughput and ability to coexist with Cubic in their settings, but higher latency/jitter; Sarpkaya et al. (2026-11-23) report BBRv3 causes severe TCP Prague throughput degradation under DualPI2 because BBR drives PI2 base probability far above CUBIC levels. Dispute: whether BBRv3 is ready for Experimental standardization and safe coexistence, or needs changed fairness/coupling behavior.
- **named_deciding_body:** IETF Congestion Control Working Group (CCWG) and IESG.
- **decision:** WGLC/publication of BBR Congestion Control as Experimental RFC; possible changes to coexistence text/algorithm.
- **decision_date:** by 2027-05-06 (draft expiry); actual WGLC/IESG date not announced.
- **date_confidence:** expiry confirmed; publication estimated.
- **decision_clock_primary_source:** {title: "draft-ietf-ccwg-bbr-07, BBR Congestion Control", url: "https://datatracker.ietf.org/doc/draft-ietf-ccwg-bbr/", publication_date: "2026-11-02 (latest revision; datatracker last updated 2026-11-18)", relevant_evidence: "Active WG draft, Intended RFC status Experimental, expires 2027-05-06; CCWG milestone submit BBR for publication as Experimental."}
- **primary_sources_read:**
  - {citation: "draft-ietf-ccwg-bbr-07, BBR Congestion Control", url: "https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-07.txt", date: "2026-11-02", what_it_establishes: "BBRv3 specification; section 5.3.3.8.1 explicit Reno/CUBIC coexistence strategy; Experimental status."}
  - {citation: "BBR Sharing Behavior with CUBIC and Reno", url: "https://arxiv.org/abs/2505.07741", date: "2025-05-12", what_it_establishes: "FABRIC experiments; steady-state/fluid models fail for BBRv3; clear discrepancies, need updated model."}
  - {citation: "Should BBR be the default TCP Congestion Control Protocol?", url: "https://arxiv.org/abs/2510.22461", date: "2025-10-25", what_it_establishes: "Counterpoint: BBR high throughput and coexistence with Cubic in tested settings; higher latency/jitter."}
  - {citation: "When Coupling Backfires: BBR-Induced L4S Degradation under DualPI2", url: "https://arxiv.org/abs/2611.31634", date: "2026-11-23", what_it_establishes: "BBRv3 causes Prague throughput degradation under DualPI2; mechanism via PI2 base probability."}
- **closest_existing_work:** arXiv 2505.07741, 2510.22461, 2611.31634; Linux BBRv3 implementation; ns-3/linux netns evaluations; IETF CCWG draft and mailing list.
- **priority_and_novelty_assessment:** High priority, medium-high novelty. Standards clock is clear; a reproducible multi-scenario fairness audit with code could influence WGLC. Crowded literature means focus on pre-registered scenarios and draft-specific claims.
- **proposed_new_result:** Build a CPU-only Linux netns or ns-3 testbed comparing BBRv3, CUBIC and Reno across buffer depth, RTT, flow count, AQM and dual-queue coupling; reproduce draft coexistence scenarios and critic scenarios; report Jain fairness, throughput share, loss, delay, and L4S Prague degradation. Differential-test kernel BBRv3 against draft pseudocode.
- **decision_changed:** CCWG/IESG decision on Experimental publication and coexistence wording; kernel/operator guidance on BBRv3 deployment; L4S deployment assumptions.
- **data_and_inputs:** Draft text; Linux kernel BBRv3/tcp_prague; ns-3 or network namespaces; tc/qdisc DualPI2; public code from arXiv papers if released; no external datasets needed.
- **cpu_feasibility:** High. Linux namespaces or ns-3 run on CPU; no GPU. Need root/netns or user-mode emulation; 8 cores enough.
- **estimated_cpu_hours:** 20-60.
- **main_risks:** Emulation differs from production; kernel version drift; many scenario combinations; prior papers already cover some scenarios; IETF may publish before analysis; DualPI2/BBR interactions sensitive to config.
- **falsification_tests:** If BBRv3 fairness index >0.9 vs CUBIC across pre-registered scenarios and Prague retains >80% throughput under DualPI2 with BBRv3 Classic traffic, critic claim is falsified. If fairness <0.7 or Prague throughput falls >50% in repeated runs, coexistence claim is falsified.
- **plausible_citing_communities:** IETF CCWG/transport researchers; Linux kernel networking maintainers; cloud/CDN operators; L4S/AQM researchers; network measurement community.
- **gate_status:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass/uncertain (crowded).
- **kill_or_shelve_reason:** Shelve if draft is published/withdrawn before experiment completes or existing papers already cover exact pre-registered grid; otherwise active.
- **next_action:** Pin kernel/ns-3 versions; implement draft coexistence scenarios and critic DualPI2 scenario; run a small pilot to confirm BBRv3 and DualPI2 are available.

---

## C5-08: NTPv5 reference-ID loop detection and mixed-version safety

- **candidate_id:** C5-08
- **domain:** time synchronization / network protocol standards
- **working_title:** Does NTPv5 56-bit reference-ID lists safely eliminate synchronization loops at Internet scale and remain robust when mixed with legacy NTPv4 servers?
- **contested_question:** Do NTPv5 random 56-bit reference-ID lists prevent multi-host synchronization loops without material false positives or downgrade attacks in mixed NTPv4/v5 topologies?
- **current_belief_or_dispute:** draft-ietf-ntp-ntpv5-10 (2026-10-29) replaces NTPv4 with a client-server-only protocol, drops symmetric/broadcast/control/private modes, uses 56-bit random reference IDs and lists to prevent synchronization loops over multiple hosts, and relies on version negotiation for backward compatibility. The draft notes NTPv5 messages are not compatible with NTPv4, and some widely used NTPv4 servers accept higher version numbers, interpret them as NTPv4, and echo the version with a zero client cookie. NTP WG milestone is Dec 2027 for the NTPv5 Specification. Dispute: whether random reference-ID lists and mixed-version negotiation are safe enough for the installed NTP pool, or create loop-detection false positives/negatives and downgrade/echo hazards.
- **named_deciding_body:** IETF Network Time Protocol (NTP) Working Group and IESG.
- **decision:** publication of NTPv5 Specification as Standards Track RFC; final reference-ID/version-negotiation text.
- **decision_date:** 2027-12-31 (NTP WG milestone Dec 2027; actual IESG/RFC date not scheduled).
- **date_confidence:** milestone confirmed; RFC publication estimated.
- **decision_clock_primary_source:** {title: "draft-ietf-ntp-ntpv5-10 and NTP WG milestones", url: "https://datatracker.ietf.org/doc/draft-ietf-ntp-ntpv5/", publication_date: "2026-10-29 (draft); WG milestone Dec 2027", relevant_evidence: "Datatracker WG state WG Document; Associated WG milestone Dec 2027 NTPv5 Specification; draft expires 2027-05-02."}
- **primary_sources_read:**
  - {citation: "draft-ietf-ntp-ntpv5-10, Network Time Protocol Version 5", url: "https://www.ietf.org/archive/id/draft-ietf-ntp-ntpv5-10.txt", date: "2026-10-29", what_it_establishes: "Client-server-only design; 56-bit reference IDs and lists for loop prevention; version negotiation; v4 servers echoing higher version and zero cookie; NTPv5 incompatible with v4."}
  - {citation: "IETF NTP WG datatracker page", url: "https://datatracker.ietf.org/wg/ntp/about/", date: "accessed 2026-12-20", what_it_establishes: "Milestones: Dec 2027 NTPv5 Specification; Jul 2027 NTS for PTP."}
- **closest_existing_work:** RFC 5905 NTPv4; NTPv5 requirements draft; NTP pool monitoring; NTS RFC 8915; NTP reference-ID loop-detection literature. No independent Internet-scale mixed-version audit located.
- **priority_and_novelty_assessment:** Medium-high priority, medium novelty. Protocol design is public and CPU simulation is straightforward; public NTP pool scanning adds empirical value. Main risk is a narrow specialist audience.
- **proposed_new_result:** Implement an NTPv5 wire parser/server simulator; model NTP pool fan-out and multi-host dependency graphs; calculate loop-detection collision/false-positive probability for 56-bit IDs; simulate mixed v4/v5 negotiation and adversarial echo/downgrade; rate-limited scan of public NTP pool servers for version-echo behavior.
- **decision_changed:** Final NTPv5 reference-ID format/list logic and version-negotiation guidance; operator migration advice.
- **data_and_inputs:** Draft text; public NTP pool server list and stratum/version metadata; NTPv4 RFC; safe low-rate active probes; simulated topologies.
- **cpu_feasibility:** High. Packet simulation, graph enumeration and low-rate probes are CPU/network-light; no GPU.
- **estimated_cpu_hours:** 20-50.
- **main_risks:** Active probing must respect pool operator norms and rate limits; public pool is not representative; adversary/model assumptions dominate; NTPv5 final text may change; draft expires before milestone.
- **falsification_tests:** If 56-bit ID collision probability is negligible at realistic pool scale (<1e-9 per query) and mixed-version simulation produces no loop or downgrade path, safety critique is weakened. If simulated adversarial or pool topologies yield frequent false positives/negatives or version-echo misclassification, design risk is confirmed.
- **plausible_citing_communities:** NTP/time-sync operators and implementers; IETF NTP/security researchers; network measurement community; critical-infrastructure operators.
- **gate_status:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass/uncertain (specialist).
- **kill_or_shelve_reason:** Shelve if NTPv5 reference-ID design is removed/changed before analysis or active pool measurement is not ethically/operationally feasible; simulation alone still viable.
- **next_action:** Build simulator from draft wire format; quantify 56-bit collision rates; design a conservative low-rate NTP pool version-echo probe.

---

## C5-09: ASPA route-leak verification under partial deployment

- **candidate_id:** C5-09
- **domain:** Internet routing security / RPKI / IETF standards
- **working_title:** Does ASPA AS_PATH verification reliably separate route leaks from legitimate paths under partial deployment and inferred AS relationships?
- **contested_question:** Does draft ASPA verification maintain acceptable false-positive/false-negative rates when ASPA objects are partial and inferred AS relationships disagree with signed provider sets?
- **current_belief_or_dispute:** draft-ietf-sidrops-aspa-verification-34 (2026-12-17) defines ASPA-based AS_PATH validation to detect route leaks and path manipulation; IESG state Evaluation::AD Followup with 2 DISCUSS, intended Proposed Standard, expires 2027-06-20. A 2026-10-12 measurement study traces 1,646 adopting ASes from Oct 2023 to Mar 2026, identifies thousands of potential route leaks across ~57 million AS paths, and reports recall up to 93% against inferred provider datasets after accounting for limited visibility. A 2026-10-28 machine-checked proof verifies core ASPA under assumptions (consistent business relationships, complete/correct ASPA objects), but finds a false-positive flaw in the proposed ASRA extension Step 4 in four-AS topologies. Dispute: whether ASPA is operationally safe/effective under real partial deployment and relationship uncertainty, and whether extensions preserve correctness.
- **named_deciding_body:** IETF SIDROPS Working Group and IESG.
- **decision:** publication of draft-ietf-sidrops-aspa-verification as Proposed Standard; resolution of IESG DISCUSSes; possible changes to verification algorithm or ASRA extension.
- **decision_date:** by 2027-06-20 (draft expiry); actual IESG decision date not scheduled.
- **date_confidence:** expiry confirmed; publication estimated.
- **decision_clock_primary_source:** {title: "draft-ietf-sidrops-aspa-verification-34", url: "https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/", publication_date: "2026-12-17 (latest revision; last updated 2026-12-17)", relevant_evidence: "Active SIDROPS draft, intended Proposed Standard, WG state Submitted to IESG for Publication, IESG Evaluation::AD Followup, has 2 DISCUSSes, expires 2027-06-20."}
- **primary_sources_read:**
  - {citation: "draft-ietf-sidrops-aspa-verification-34", url: "https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/", date: "2026-12-17", what_it_establishes: "Current ASPA verification algorithm and IESG evaluation state."}
  - {citation: "A First Look at ASPA: Deployment, Route Leaks, and AS Relationships", url: "https://doi.org/10.1145/3777912.3839812", date: "2026-10-12", what_it_establishes: "1,646 adopting ASes, thousands of potential leaks across ~57M AS paths, recall up to 93% against inferred providers."}
  - {citation: "Securing Internet Routing: Machine-Checked Proofs for ASPA Route-Leak Detection and a False-Positive Flaw in the ASRA Extension", url: "https://doi.org/10.5281/zenodo.23734449", date: "2026-10-28", what_it_establishes: "Lean 4 proofs for core ASPA under stated assumptions; ASRA Step 4 false positives in four-AS topologies; code at github.com/otoinobuo/aspa-verify."}
  - {citation: "Code and run outputs for ASPA adopter planning for route-leak protection under AS-relationship drift", url: "https://doi.org/10.5281/zenodo.23790329", date: "2026-10-30", what_it_establishes: "3,890 ASes published ASPA objects on 2026-10-28; robust deployment planning under relationship uncertainty."}
- **closest_existing_work:** A First Look at ASPA (2026); machine-checked ASPA/ASRA analysis (2026); ASPA adopter planning code (2026); RPKI/ASPA measurement blogs and IESG reviews.
- **priority_and_novelty_assessment:** High priority, high novelty. Public BGP/RPKI data and a live IESG decision; independent replay can quantify real-world invalid/unknown rates and disagreement with inferred relationships. Crowded measurement space but direct policy relevance.
- **proposed_new_result:** Implement draft ASPA verification over public RIB/update snapshots (RouteViews/RIPE RIS) joined to current RPKI ASPA objects; compute Valid/Invalid/Unknown distributions, suspected false positives against valley-free/CAIDA relationships, sensitivity to missing ASPA coverage, and ASRA false-positive exposure. Publish reproducible replay code and per-AS risk table.
- **decision_changed:** IESG decision on ASPA RFC and ASRA extension; RIR/operator guidance on ASPA publication and validator deployment.
- **data_and_inputs:** RPKI ASPA objects (RIR/validator dumps), RouteViews/RIPE RIS BGP RIBs/updates, CAIDA AS Relationships, PeeringDB, draft algorithm and ASRA spec; public measurement code from Zenodo.
- **cpu_feasibility:** High/medium. Parsing selected BGP snapshots and running graph checks is CPU; full update streams large but sampled RIBs fit disk.
- **estimated_cpu_hours:** 40-100.
- **main_risks:** BGP data volume; incomplete visibility; inferred relationships are ground truth with error; IESG may publish before study; ASPA objects change daily; ASRA may be out of scope.
- **falsification_tests:** If replay yields <1% Invalid among valley-free paths and false-positive rate <1% on inferred legitimate paths across snapshots, ASPA safety critique is weakened. If false positives >5% or Unknown >50% in partial deployment, operational efficacy claim is weakened.
- **plausible_citing_communities:** IETF SIDROPS/RPKI community; network operators and IXPs; BGP security/measurement researchers; RIR policy analysts.
- **gate_status:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if ASPA RFC is published/withdrawn before replay completes or RPKI ASPA objects are unavailable; otherwise active.
- **next_action:** Download current ASPA objects and one RouteViews/RIPE RIS snapshot; implement draft verification and a baseline valley-free checker; compute Invalid/Unknown counts.

---

## C5-10: L4S Classic-ECN guidance vs BBRv3-induced Prague starvation

- **candidate_id:** C5-10
- **domain:** congestion control / L4S deployment / IETF operational guidance
- **working_title:** Does draft L4S Classic-ECN operational guidance cover BBRv3 Classic traffic that starves TCP Prague under DualPI2?
- **contested_question:** Is the IETF L4S coexistence guidance sufficient for deployment when widely deployed BBRv3 occupies the Classic queue at a DualPI2 bottleneck, or does coupling assume Reno-like Classic behavior and fail even when Classic-ECN detection is correct?
- **current_belief_or_dispute:** draft-ietf-tsvwg-l4sops-10 (2026-07-06), Operational Guidance on Coexistence with Classic ECN during L4S Deployment, focuses on L4S versus original Classic ECN at RFC3168 bottlenecks, discusses detection and mitigation of fairness problems, and is In WG Last Call with TSVWG milestone Mar 2027. It says false negatives can reduce throughput of non-L4S flows and recommends limiting L4S to application-limited latency-sensitive flows where risk is significant. Sarpkaya et al. (2026-11-23) report BBRv3 can drive PI2 base probability far above CUBIC levels under DualPI2 and cause severe TCP Prague throughput degradation, even though BBRv3 is a Classic congestion control. Dispute: whether Classic-ECN detection and current guidance cover this heterogeneous-Classic failure mode, or deployment guidance must add BBR-specific detection/mitigation.
- **named_deciding_body:** IETF Transport Area Working Group (TSVWG) and IESG.
- **decision:** WGLC/publication of L4S operational guidance as Informational RFC and any added BBR/heterogeneous Classic guidance.
- **decision_date:** 2027-03-31 (TSVWG milestone); actual RFC date estimated.
- **date_confidence:** milestone confirmed; publication estimated.
- **decision_clock_primary_source:** {title: "draft-ietf-tsvwg-l4sops-10 and TSVWG milestones", url: "https://datatracker.ietf.org/doc/draft-ietf-tsvwg-l4sops/", publication_date: "draft 2026-07-06; milestone 2027-03-31", relevant_evidence: "Datatracker: WG state In WG Last Call; associated milestone Mar 2027 Submit Operational Guidance for Deployment of L4S as Informational RFC; draft expires 2027-01-07."}
- **primary_sources_read:**
  - {citation: "draft-ietf-tsvwg-l4sops-10, Operational Guidance on Coexistence with Classic ECN during L4S Deployment", url: "https://www.ietf.org/archive/id/draft-ietf-tsvwg-l4sops-10.txt", date: "2026-07-06", what_it_establishes: "Guidance scope Classic ECN bottlenecks; false-negative risk; detection recommendations; WGLC status; expiry 2027-01-07."}
  - {citation: "When Coupling Backfires: BBR-Induced L4S Degradation under DualPI2", url: "https://arxiv.org/abs/2611.31634", date: "2026-11-23", what_it_establishes: "BBRv1/v2/v3 under DualPI2; BBRv3 causes Prague throughput degradation; coupling designed for Reno-like Classic controls."}
  - {citation: "RFC 9330, L4S Architecture", url: "https://datatracker.ietf.org/doc/rfc9330/", date: "January 2023", what_it_establishes: "L4S architecture and dual-queue coupled congestion control context."}
- **closest_existing_work:** draft-ietf-tsvwg-l4sops; arXiv 2611.31634; L4S architecture RFC 9330; Linux TCP Prague/DualPI2; L4S fairness literature.
- **priority_and_novelty_assessment:** High priority, high novelty. Direct contradiction between operational guidance scope and new BBRv3 evidence; short WGLC clock. CPU test can produce concrete deployment matrix.
- **proposed_new_result:** Emulate DualPI2 and classic RFC3168 bottlenecks with Linux netns or ns-3; run TCP Prague against CUBIC, Reno, and BBRv3 Classic traffic; test l4sops detection/mitigation and measure throughput, delay, coupling mark probability; produce a failure-mode matrix and minimal guidance patch.
- **decision_changed:** L4S ops RFC content and operator deployment advice; whether BBRv3 is treated as a special Classic traffic class; L4S pacing/coupling recommendations.
- **data_and_inputs:** Draft text; Linux kernel TCP Prague/BBRv3; tc qdisc DualPI2/fq_codel; ns-3; public code from arXiv paper if released.
- **cpu_feasibility:** High. Namespace/ns-3 emulation is CPU-only; 8 cores enough for small topology sweeps.
- **estimated_cpu_hours:** 20-50.
- **main_risks:** Kernel/qdisc versions and configs; emulation vs production; BBRv3 interactions sensitive to RTT/target; guidance may already mention heterogeneous Classic controls; WGLC may close before results.
- **falsification_tests:** If Prague retains >80% throughput against BBRv3 Classic traffic across DualPI2 target/RTT grid and l4sops detection flags the path, guidance gap is falsified. If Prague falls >50% while Classic-ECN detection says path safe, gap is confirmed.
- **plausible_citing_communities:** IETF TSVWG/L4S researchers; Linux networking/qdisc maintainers; ISP and CDN operators; congestion-control/AQM measurement community.
- **gate_status:** G0 pass; G1 pass; G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if WGLC closes and RFC publishes before experiment or BBRv3/DualPI2 unavailable in CPU testbed; otherwise active.
- **next_action:** Verify Linux kernel supports BBRv3 and TCP Prague; build minimal DualPI2 netns with Prague vs BBRv3; pilot throughput ratio.

---

## C5-11: Post-quantum DNSSEC: MTL-ML-DSA deployability

- **candidate_id:** C5-11
- **domain:** DNS security / post-quantum cryptography / standards
- **working_title:** Does Merkle Tree Ladder ML-DSA make post-quantum DNSSEC deployable within DNS size, state, and rollover constraints?
- **contested_question:** Does MTL-ML-DSA reduce post-quantum DNSSEC signature/bandwidth/CPU costs enough for real zones and resolvers without introducing unacceptable ladder-state, deduplication, or rollover fragility?
- **current_belief_or_dispute:** draft-kaizer-dnsop-ml-dsa-mtl-dnssec-07 (2026-12-16) specifies MTL-ML-DSA for DNSSEC using ML-DSA-44 with SHAKE-128. It says MTL reduces size/bandwidth/computation because RRSIGs carry Merkle proofs and only occasionally signed MTLs; optional deduplication trades storage/compute benefits for tracking signed ladder state. FIPS 204 ML-DSA-44 has 1,312-byte public key and 2,420-byte signature, much larger than legacy DNSSEC signatures. Competing SLH-DSA-MTL, plain ML-DSA, and local resolver algorithm-policy drafts are active; DNSOP discussed PQC DNSSEC at IETF 127 and drafts were updated 2026-12-16. Dispute: whether MTL complexity/state is worth it versus simpler algorithms, and whether deployed DNS transport/rollover can absorb the sizes.
- **named_deciding_body:** IETF DNSOP Working Group and IESG.
- **decision:** WG adoption/algorithm selection for post-quantum DNSSEC; IANA algorithm-code allocation and publication path.
- **decision_date:** IETF 128, 2027-03-06 to 2027-03-12 (next plenary; DNSOP decision expected but not formally scheduled).
- **date_confidence:** meeting dates confirmed; specific decision estimated.
- **decision_clock_primary_source:** {title: "IETF 128 Kuala Lumpur and draft-kaizer-dnsop-ml-dsa-mtl-dnssec-07", url: "https://www.ietf.org/meeting/128/", publication_date: "meeting 2027-03-06 to 2027-03-12; draft 2026-12-16", relevant_evidence: "IETF 128 page states meeting runs 6 Mar 2027 to 12 Mar 2027. Draft is active individual Standards Track, expires 2027-06-19; DNSOP has multiple active PQC DNSSEC drafts but no WGLC milestone verified."}
- **primary_sources_read:**
  - {citation: "draft-kaizer-dnsop-ml-dsa-mtl-dnssec-07", url: "https://datatracker.ietf.org/doc/draft-kaizer-dnsop-ml-dsa-mtl-dnssec-07/", date: "2026-12-16", what_it_establishes: "MTL-ML-DSA-44 DNSSEC spec; size/bandwidth/computation rationale; signed ladder state tradeoff; expires 2027-06-19."}
  - {citation: "FIPS 204, Module-Lattice-Based Digital Signature Standard", url: "https://doi.org/10.6028/NIST.FIPS.204", date: "2024-08-13", what_it_establishes: "ML-DSA-44 public key 1,312 bytes, signature 2,420 bytes; ML-DSA-65 1,952/3,309; ML-DSA-87 2,592/4,627."}
  - {citation: "IETF 128 Kuala Lumpur meeting page", url: "https://www.ietf.org/meeting/128/", date: "2027-03-06 to 2027-03-12", what_it_establishes: "Next plenary dates for DNSOP decision window."}
  - {citation: "draft-fregly-dnsop-slh-dsa-mtl-dnssec-06 and draft-sheth-pqc-dnssec-strategy-02", url: "https://datatracker.ietf.org/doc/draft-fregly-dnsop-slh-dsa-mtl-dnssec/", date: "2026-10-01 and 2026-10-16", what_it_establishes: "Competing PQC DNSSEC approaches and strategy activity; no consensus algorithm verified."}
- **closest_existing_work:** Verisign MTL-ML-DSA draft; SLH-DSA-MTL draft; PQC DNSSEC strategy/considerations drafts; IETF 127 DNSOP MTL update; DNSSEC operational practices.
- **priority_and_novelty_assessment:** High priority, high novelty. Live standards competition, concrete sizes/state tradeoffs, CPU simulation can inform DNSOP before IETF 128. Decision timing is less firm than other IETF dossiers.
- **proposed_new_result:** Implement/simulate MTL-ML-DSA vs SLH-DSA-MTL vs plain ML-DSA in DNSSEC: zone signing, DNSKEY/RRSIG wire sizes, UDP/TCP response packet counts, resolver validation CPU, cache state, deduplication, ladder rollover and failure recovery. Publish an operational cost/failure matrix and minimal zone-size thresholds.
- **decision_changed:** DNSOP choice of PQC DNSSEC approach and IANA code points; resolver/authoritative implementation design; guidance on when MTL state is justified.
- **data_and_inputs:** Drafts; FIPS 204/205; DNSSEC test zones (e.g., signed root/com example zones or synthetic zones); liboqs/OpenSSL/Rust crypto bindings; DNS packet tools; no private data.
- **cpu_feasibility:** High. Signing/verification benchmarks and DNS packet simulation are CPU; crypto operations moderate. ML-DSA verification on CPU is fine at test scale.
- **estimated_cpu_hours:** 30-70.
- **main_risks:** Cryptographic library maturity; MTL draft not final; implementation bugs could dominate; DNSOP decision may not happen at IETF 128; WG may prefer SLH-DSA or plain ML-DSA; security proof not independently verified.
- **falsification_tests:** If MTL-ML-DSA cuts signed-zone/response bytes and verification cost by >5x vs plain ML-DSA at realistic zone sizes and survives rollover/loss-of-state tests, deployability claim is supported. If dedup/state causes validation failures or savings <2x, complexity concern is confirmed.
- **plausible_citing_communities:** IETF DNSOP/DNSSEC implementers; TLD/registrar/DNS operator community; post-quantum cryptography engineers; resolver and CDN operators.
- **gate_status:** G0 pass; G1 uncertain (IETF 128 date confirmed, specific decision not); G2 pass; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve if DNSOP chooses another algorithm or no decision appears by IETF 129; otherwise active.
- **next_action:** Check DNSOP IETF 128 agenda when posted; build a minimal MTL prototype or simulation using draft wire structures and FIPS 204 sizes.

---

## C5-12: EPIC non-model metazoan promoter generalization

- **candidate_id:** C5-12
- **domain:** regulatory genomics / sequence-to-function models / community benchmark
- **working_title:** Do sequence-to-function models learn general eukaryotic transcription-initiation principles that transfer to five non-model metazoans?
- **contested_question:** Do models trained on human/model organisms predict transcription initiation in non-model metazoans from DNA sequence alone, or do benchmark gains reflect leakage, dinucleotide shortcuts, or species-specific memorization?
- **current_belief_or_dispute:** EPIC preprint (2026-09-24) introduces the Eukaryotic Promoter and transcription Initiation prediction Challenge. Teams receive strand-specific single-nucleotide-resolution initiation profiles for 80-95% of the genome and predict the remainder from DNA sequence alone. Five understudied animals span three phyla: octopus, oyster, milkweed bug, Indian meal moth, shark. Challenge closes 2026-12-31. Teams clearing the dinucleotide precision baseline are invited to consortium authorship; winners invited for personal authorship. Dispute: reported sequence-to-function model gains may not reflect genuine eukaryotic transcription principles or generalize beyond humans and primary model species.
- **named_deciding_body:** EPIC organizers and post-challenge consortium.
- **decision:** challenge winners/results and post-challenge publication; baseline-clearing threshold and consortium conclusions on cross-species generalization.
- **decision_date:** closes 2026-12-31 (confirmed); results/winners and publication expected 2027 (estimated).
- **date_confidence:** close confirmed; results/publication estimated.
- **decision_clock_primary_source:** {title: "EPIC: An open community challenge for sequence-based prediction of transcription initiation in five non-model metazoans", url: "https://doi.org/10.64898/2026.09.16.752171", publication_date: "2026-09-24", relevant_evidence: "Preprint states EPIC is open to everyone and closes on December 31, 2026; teams clearing dinucleotide precision baseline invited to consortium authorship, winners invited for personal authorship."}
- **primary_sources_read:**
  - {citation: "EPIC: An open community challenge for sequence-based prediction of transcription initiation in five non-model metazoans", url: "https://doi.org/10.64898/2026.09.16.752171", date: "2026-09-24", what_it_establishes: "Task, five species/three phyla, 80-95% genome observed, closes 2026-12-31, baseline and authorship rules."}
- **closest_existing_work:** EPIC preprint; sequence-to-function benchmarks (Enformer, Borzoi, Basenji, AlphaGenome etc.); cross-species promoter prediction; TSS prediction literature.
- **priority_and_novelty_assessment:** High priority, high novelty. Fresh blind challenge with explicit non-model species and near-term close; a CPU-only baseline/leakage audit can test whether deep-model gains are real. Participation itself may need GPU, but post-challenge reanalysis is CPU.
- **proposed_new_result:** After challenge release, audit submissions and baselines: reproduce dinucleotide/GC/strand/TSS-distance baselines; test calibration, cross-phylum transfer, motif enrichment, and leakage/shortcut features; quantify how much deep-model gain remains over simple baselines and whether errors concentrate in species with few training examples.
- **decision_changed:** Challenge winners/consortium claims about generalizable transcription-initiation models; benchmark design for future non-model species.
- **data_and_inputs:** EPIC challenge data (five genomes and initiation profiles), submissions/predictions after close, baseline definitions, species taxonomy; public DNA sequence. Potential access restrictions until challenge closes.
- **cpu_feasibility:** Medium-high for post-challenge audit and simple baselines; training large sequence models is GPU-heavy. CPU-only researcher should focus on evaluation/leakage audit, not model training.
- **estimated_cpu_hours:** 30-80.
- **main_risks:** Challenge data/submissions not public until after close; deep-model training infeasible on CPU; species phylogeny confounds; baseline definition may be too weak; publication may slip beyond 2027.
- **falsification_tests:** If deep models outperform the strongest simple sequence baseline by <5% relative and cross-phylum transfer is poor, general-principle claim is weakened. If simple dinucleotide/TSS baselines recover most performance, shortcut concern is confirmed. If top models beat strong baselines across all five species with calibrated uncertainty, generalization is supported.
- **plausible_citing_communities:** regulatory genomics/sequence-to-function ML; evolutionary genomics; non-model organism bioinformatics; benchmark/evaluation researchers.
- **gate_status:** G0 pass; G1 pass/uncertain (close confirmed, results 2027 estimated); G2 uncertain (training GPU; audit CPU); G3 uncertain until release; G4 pass.
- **kill_or_shelve_reason:** Shelve if challenge data/submissions never released or results postponed beyond 2027; otherwise audit is feasible.
- **next_action:** Register/watch EPIC site; download post-close data; implement dinucleotide and GC/strand baselines immediately.

---

## C5-13: Anthropic x Adaptyv LLM protein-design hit rates

- **candidate_id:** C5-13
- **domain:** protein design / agentic AI / prospective experimental benchmark
- **working_title:** Do LLM-agent-designed binders achieve the claimed 26.8% hit rate and competition-winning performance in the prospective Anthropic x Adaptyv challenges?
- **contested_question:** Does Claude/LLM-agent protein design generalize to prospective targets at the hit rates claimed by the 2026 case study, or do target selection, assay thresholds, and retrospective comparison inflate performance?
- **current_belief_or_dispute:** Adaptyv blog (2026-08-20) reports Anthropic tested Claude models on 16 targets: 1,320 designs, 354 bound, 26.8% average hit rate, only one target with 0 binders; compared with prior Adaptyv Protein Design Competitions, Claude designs had higher success rates and would have won 5 of 6, yielding tighter binders; sequences and experimental data released on Proteinbase. Anthropic and Adaptyv then ran a five-challenge competition: Sep 28-Nov 9 2026, $1M+ experimental validation for >5,000 designs, all experimental results published openly on Proteinbase; Challenge 5 closed for submissions. Dispute: whether the case-study hit rate and competition-winning claim hold prospectively across five disease/mechanism targets, and whether LLM-agent design beats specialized protein-design methods.
- **named_deciding_body:** Anthropic and Adaptyv Biosystems (joint competition sponsors and wet-lab validator).
- **decision:** prospective challenge results/winners and public experimental dataset; interpretation of LLM-agent protein-design performance.
- **decision_date:** competition submissions closed 2026-11-09; experimental results expected 2027 (estimated; exact publication date not announced).
- **date_confidence:** close confirmed; results/publication estimated.
- **decision_clock_primary_source:** {title: "Anthropic x Adaptyv Protein Design Competition", url: "https://proteinbase.com/competitions/anthropic-adaptyv-2026", publication_date: "accessed 2026-12-20; competition schedule Sep 28-Nov 9 2026", relevant_evidence: "Page states five challenges Sep 28-Nov 9 2026, $1M+ experimental validation for >5,000 designs, all experimental results published openly on Proteinbase, Challenge 5 closed for submissions."}
- **primary_sources_read:**
  - {citation: "Anthropic x Adaptyv Protein Design Competition", url: "https://proteinbase.com/competitions/anthropic-adaptyv-2026", date: "accessed 2026-12-20", what_it_establishes: "Five challenges, dates, open results commitment, selection by Claude-based workflow, challenge 5 closed."}
  - {citation: "Case study: Benchmarking Claude protein designs in the wet lab", url: "https://www.adaptyvbio.com/blog/anthropic-1", date: "2026-08-20", what_it_establishes: "1,320 designs, 354 bound, 26.8% hit rate, one zero-hit target, would have won 5 of 6 prior competitions; sequences/data on Proteinbase."}
- **closest_existing_work:** Adaptyv 2024 EGFR competition (1,800+ designs, 601 characterized; bioRxiv 2025-04-23); Adaptyv 2026 Claude case study; Anthropic x Adaptyv 2026 competition; protein design benchmarks (Runs N’ Poses is ligand cofolding, not binder design).
- **priority_and_novelty_assessment:** Medium-high priority, high public interest. Prospective wet-lab dataset will be widely cited; independent statistical audit can catch selection/assay issues. CPU-only researcher cannot generate new wet-lab data, so role is audit/reanalysis.
- **proposed_new_result:** Pre-register audit of public Proteinbase results: hit-rate CIs per target and pool, assay-threshold sensitivity, comparison with prior Adaptyv competitions and specialized methods, calibration of in-silico scores, selection-bias/multiple-testing analysis, and reproducibility of winner ranking. Deliverable: independent statistical report and analysis code.
- **decision_changed:** Claims that LLM agents match/exceed expert protein designers; future competition design and assay reporting standards; investment/benchmark narratives around agentic biology.
- **data_and_inputs:** Proteinbase competition pages and public experimental results; Adaptyv 2026 blog case study; prior Adaptyv EGFR competition data; sequences, expression/binding measurements, assay thresholds, selection prompts.
- **cpu_feasibility:** Medium. No wet lab or GPU required for statistical audit; optional CPU sequence/feature analysis. Data likely tabular, fits easily.
- **estimated_cpu_hours:** 10-30.
- **main_risks:** Results not yet released; assay formats/targets differ; selection by Claude workflow introduces confounding; no access to raw plate data; competition participants may use varied methods; sponsor has incentive.
- **falsification_tests:** If prospective pooled hit rate is within 5 percentage points of 26.8% and top methods beat baselines per target with consistent assay thresholds, case-study claim is supported. If pooled hit rate <10% or results are explained by one target/assay, generalization claim is falsified.
- **plausible_citing_communities:** protein design/ML bio researchers; AI-agent science developers; synthetic biology/biotech; benchmark/evaluation and research-integrity groups.
- **gate_status:** G0 pass; G1 pass/uncertain (results expected 2027 but no date); G2 pass; G3 uncertain until release; G4 pass.
- **kill_or_shelve_reason:** Shelve if Proteinbase does not publish experimental results in 2027 or only aggregate marketing summaries appear; otherwise active.
- **next_action:** Monitor Proteinbase competition page and Adaptyv blog; draft pre-registration for hit-rate/assay-threshold audit now.

---

## Verification and screening notes

- Corrected handoff error: primary UniProt TrEMBL statistics show 2026_02 removed 53,321,678 entries relative to 2026_01 (202,556,314 to 149,234,636), not ~103M in that single release. The ~125.9M figure is cumulative 2025-2026 movement to UniParc in the NAR Genomics and Bioinformatics paper. Both facts are recorded in C5-06.
- Unverified/excluded: a purported Poreva Open April 2027 protein-design clock could not be verified from primary sources; poreva.ai and poreva.com resolved to parked/lander pages on 2026-12-20. Excluded.
- Screened but not dossiered: Oxford Nanopore adapter/barcode contamination in GenBank (BMC Genomics 2026-04-06, DOI 10.1186/s12864-026-12805-9; 5,782 accessions, 13,734 fragments). Strong integrity finding, but no NCBI FCS/UniVec decision with a verified 2027 clock was found; NCBI FCS GitHub last release checked was v0.5.5 dated 2025-03-18. Keep as watchlist, not a timed candidate.
- Decision dates marked estimated are not promises. Re-check primary sources before investing compute, especially C5-02, C5-03, C5-05, C5-06, C5-11, C5-12, C5-13.
