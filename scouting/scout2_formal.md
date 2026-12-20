# Scout 2: SAT/SMT, formal methods, verification, algorithms, complexity, combinatorics

Scouting date: 2026-12-20. Scope: solo, CPU-only (8 cores, 16 GB RAM, about 60 GB disk), Python/C/Rust, at most about $20 cloud. All URLs below were fetched during scouting unless marked otherwise. Dates are publication or event dates, not scouting dates. "Not peer reviewed" means no peer-review record was found, not that a submission does not exist.


## Gate rubric used here

The prompt did not define G0-G4. I use: **G0** = named deciding body plus a primary-source clock supporting a decision by 2027-12-20; **G1** = live, specific, unresolved or contested claim; **G2** = a decisive CPU-only test is plausible on the stated machine; **G3** = a new result remains after accounting for authors’ own checks; **G4** = at least three credible citing communities and manageable execution risk. Pass/fail/uncertain are guesses.

## Ranking: three strongest

1. **C2-01, S(13)=45 and the sorting-network table.** Largest immediate mismatch between a fresh kernel-checked result and a public reference table. Two independent proof tracks plus a dated table revert make the clock unusually concrete. Main caveat: independent *search* is infeasible; the solo contribution is proof and reduction checking, possibly memory-heavy.
2. **C2-03, ProoVer 2026 answer-key dispute.** A released post-competition checker claims 137/138 against an official top score of 111/138 and identifies two specific malformed proofs. Small artifact, sharp claim, annual decision forum, and a result either way (scoring errata or a refutation of the complaint).
3. **C2-02, 112-vertex Petersen-coloring counterexample.** A 50-year-class conjecture has a tiny explicit witness and separately checked DRAT certificates. Independent reconstruction is cheap and high impact. Main caveat: peer-review clock is not scheduled.

---

## C2-01

- **candidate_id:** C2-01
- **domain:** algorithms / sorting networks / computer-assisted and kernel-checked proof
- **working_title:** Does S(13)=45, and is the public sorting-network lower-bound table stale?
- **contested_question:** Every 13-channel sorting network has at least 45 comparators, so S(13)=45 and Dobbelaere’s post-revert lower bound 43 is no longer the best proved bound.
- **current_belief_or_dispute:** Dobbelaere reverted lower bounds for n>=13 on 2026-11-20 after the Van Voorhis proof was challenged. The table history still showed that revert on 2026-12-20. Tomar’s correction paper (PDF created 2026-08-31) says the published Van Voorhis proof is invalid as written, but explicitly leaves the best published bound S(13)>=43 untouched. Tomar’s later Zenodo v7 (2026-12-04) claims S(13)=45 and seven further lower bounds (eight values in all), using computer search plus a kernel-checked Lean proof. I found no journal peer-review record and no Dobbelaere history entry accepting 45.
- **named_deciding_body:** Bert Dobbelaere, maintainer of the public sorting-network table; plus peer reviewers for Tomar’s manuscript and independent Lean proof checkers.
- **decision:** Accept or reject the 45 lower-bound proof; if accepted, raise S(13) from 43 to 45 and update the related lower bounds in the table.
- **decision_date:** Rolling; expected by 2027-03-31 for table response, later for peer review. No fixed verdict date published.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"List of sorting networks, History","url":"https://bertdobbelaere.github.io/sorting_networks.html","publication_date":"accessed 2026-12-20; history entries 2026-11-20 and 2026-12-19","relevant_evidence":"History says 2026-11-20 Reverting lower bounds for networks with 13 or more inputs due to error in proof in [VVoorh72]. Later entries through 2026-12-19 concern upper-bound networks, not acceptance of 45. This establishes an active maintained table and a dated unresolved state."}
- **primary_sources_read:**
  - {"citation":"T. S. Tomar, Twenty tabulated lower bounds for sorting networks rest on an invalid proof: an audit of Van Voorhis (1972), and a partial repair","url":"https://mericanii.com/work/s13/paper-correction.pdf","date":"PDF metadata 2026-08-31","what_it_establishes":"Alleges false equations (5)-(6), a size-optimal three-comparator counterexample to the pruning step, and dependence of twenty table entries; explicitly says S(13)>=43 is untouched."}
  - {"citation":"T. S. Tomar, Sorting networks on 13 to 20 inputs need 45, 50, 55, 60, 66, 71, 76 and 81 comparators, Zenodo v7","url":"https://zenodo.org/records/24845910","date":"published 2026-12-04","what_it_establishes":"Current claim S(13)=45, S(16)=60 and stronger lower bounds; notes Dobbelaere’s 2026-11-20 revision still lists 43 etc.; says proofs use computer searches."}
  - {"citation":"T. S. Tomar, A kernel-checked Lean proof that sorting networks on 13 inputs need 45 comparators, Zenodo v2 dataset","url":"https://zenodo.org/records/23603571","date":"published 2026-10-23","what_it_establishes":"Theorem Sortnet.S13_ge_45; says checked entirely by Lean’s kernel with no native_decide; lists axioms propext, Classical.choice, Quot.sound; generated data total 11.03 GB."}
- **closest_existing_work:** Juille’s 45-comparator upper-bound network; Harder’s computer-assisted S(11)=35 method extended by Tomar; Tomar’s own Python/Go replay and Lean proofs; Dobbelaere’s maintained table.
- **priority_and_novelty_assessment:** The headline result is already claimed by Tomar, so claiming S(13)=45 first is not novel. Novel, useful work is independent semantic and kernel checking, reconciliation of competing proof tracks, and a public errata note. Very high timing value, moderate originality.
- **proposed_new_result:** An independent verification report that (a) replays the Lean kernel proof without native_decide on a fresh toolchain, (b) checks the finite certificate generators against the mathematical sorting-network statement, and (c) gives Dobbelaere a signed-off 43-to-45 update or a concrete counterexample/gap.
- **decision_changed:** Accepted proof changes the public lower bound from 43 to 45 and propagates higher lower bounds; a gap leaves 43 as the best proved lower bound and isolates the failed certificate.
- **data_and_inputs:** Dobbelaere’s networks and history; Zenodo v7 paper; 11.03 GB Lean dataset in 22 archives; the correction paper; optionally the earlier proof supplements.
- **cpu_feasibility:** Mixed. Verifying a supplied 45-comparator network takes milliseconds. Exhaustive search for a 44-comparator network is far beyond the machine: the project page estimates over 20,000 TB RAM for direct brute force. The realistic solo path is kernel/proof checking and independent validation of the reduction. The 11 GB generated data may strain 16 GB RAM even though the task is CPU-only; measure one archive before committing.
- **estimated_cpu_hours:** 8-40 CPU-hours for kernel/proof replay and independent certificate checks, plus I/O; memory risk unresolved.
- **main_risks:** Lean replay exceeds 16 GB; data archives unavailable or costly; proof depends on a semantic reduction from sorting networks that a kernel check alone does not audit; manuscript is not refereed; public table may update before work completes.
- **falsification_tests:** Find a valid 44-comparator 13-sorter; find sorryAx/native_decide or an unsound axiom in the final dependency list; produce two accepted networks on which the claimed lower-bound certificate fails; show Dobbelaere’s listed 43 remains justified by another proof.
- **plausible_citing_communities:** SAT/constraint programming and comparator-network research; proof assistants and formalized combinatorics; algorithms and sorting-network/hardware design.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: uncertain, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if a clean Lean replay cannot fit 16 GB or the generated certificate archives cannot be fetched; do not spend weeks attempting an independent 44-search.
- **next_action:** Read the v7 verification section, inspect archive sizes and Lean toolchain requirements, then replay the smallest independent proof track and record peak RSS.


## C2-02

- **candidate_id:** C2-02
- **domain:** graph theory / SAT certificates
- **working_title:** Independent validation of the 112-vertex Petersen-coloring counterexample
- **contested_question:** There exists a simple connected bridgeless cubic graph on 112 vertices with no Petersen coloring, equivalently no normal 5-edge-coloring.
- **current_belief_or_dispute:** Putman posted an explicit graph, two direct SAT encodings, CaDiCaL UNSAT runs and drat-trim certificates on 2026-08-08. The author says the result is not peer reviewed and explicitly does not claim 112 is minimal. No public refutation was found. A separately verified nonisomorphic D3-symmetric 112-vertex example is also claimed.
- **named_deciding_body:** Author and arXiv/peer reviewers; the graph-theory community for acceptance and citation.
- **decision:** Independent verification or refutation of the graph’s stated properties and noncolorability.
- **decision_date:** Rolling; expected within 12 months, by 2027-06-30. No scheduled refereeing deadline.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"A 112-Vertex Counterexample to the Petersen Coloring Conjecture","url":"https://arxiv.org/abs/2608.10012","publication_date":"2026-08-08","relevant_evidence":"Only v1 was present when checked; abstract states explicit construction, SAT UNSAT, drat-trim verification, and that minimality is not addressed. Establishes a fresh, unrefereed claim available for independent checking."}
- **primary_sources_read:**
  - {"citation":"Bryce Putman, A 112-Vertex Counterexample to the Petersen Coloring Conjecture, arXiv:2608.10012","url":"https://arxiv.org/abs/2608.10012","date":"submitted 2026-08-08","what_it_establishes":"Explicit 112-vertex simple bridgeless cubic graph, direct SAT encodings, CaDiCaL 3.0.1 UNSAT, drat-trim checks, nonminimality disclaimer."}
  - {"citation":"Bryce Putman, Zenodo record 21845291, version 1.1.0","url":"https://zenodo.org/records/21845291","date":"published 2026-08-08","what_it_establishes":"Graph SHA-256 digest, 112 vertices and 168 edges, 277.3 MB DRAT archive, compact 889.7 KB ancillary archive, second counterexample, explicit not-yet-peer-reviewed statement."}
- **closest_existing_work:** Jaeger’s Petersen-coloring conjecture; the theorem of Ma, Mattiolo, Steffen and Wolf used to infer infinitely many examples; the author’s own two SAT encodings and DRAT runs.
- **priority_and_novelty_assessment:** Refuting a longstanding conjecture is very high impact. The author already ran two encodings and DRAT, so a duplicate run adds limited novelty. Novel value is a third independently written semantic checker, an explicit human-readable obstruction, and checking the infinite-family implication.
- **proposed_new_result:** A standalone verification package that reconstructs the graph from the paper’s recipe, checks simplicity/cubic/bridgelessness without trusting the author’s code, implements Petersen and normal-5 colorability independently, checks UNSAT via a second proof checker, and certifies the Ma-Mattiolo-Steffen-Wolf hypotheses.
- **decision_changed:** Valid example refutes the conjecture and becomes a citable graph; a semantic or certificate failure withdraws the claimed disproof.
- **data_and_inputs:** 112-vertex graph recipes and hash; 168-edge list; direct SAT formulas; 277.3 MB DRAT archive; 889.7 KB ancillary package.
- **cpu_feasibility:** High. Graph checks are negligible; SAT solving or DRAT checking on 168-edge cubic instances should fit comfortably in minutes to a few CPU-hours and well under 16 GB. Re-encoding adds robustness.
- **estimated_cpu_hours:** 0.2-4 CPU-hours.
- **main_risks:** A shared modeling mistake between both author encodings; graph recipe or relabeling error; DRAT checker bug; citing minimum 112 although author does not claim it; prior peer-review outcome unknown.
- **falsification_tests:** Find a Petersen coloring or normal 5-edge-coloring of the explicit graph; find a bridge, loop or non-cubic vertex; verify a DRAT proof as invalid; show the general infinite-family theorem’s hypotheses fail.
- **plausible_citing_communities:** graph theory and combinatorics; SAT solving and certified combinatorial search; formal methods / proof-producing computation.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if an independently written coloring search finds a valid coloring; otherwise this is an inexpensive, high-upside verification.
- **next_action:** Download the 889.7 KB ancillary archive, extract the graph recipe and explicit labeling, and write a coloring checker with no shared code.


## C2-03

- **candidate_id:** C2-03
- **domain:** automated reasoning / proof checking competition
- **working_title:** ProoVer 2026: does ProofGuard 1.1 expose two mislabeled valid proofs and a 137/138 scoring failure?
- **contested_question:** Two proofs labeled valid in the ProoVer 2026 answer key are malformed under the competition rules, so the official scores understate ProofGuard and reward unsound acceptance.
- **current_belief_or_dispute:** Official StarExec/TPTP results list GAPT 2.20 first at 111/138, VaLeaDate 98, Norgler 93, and ProofGuard 1.0 at 49. On 2026-11-19 ProofGuard released v1.1, claiming 137 of 138 points on the 91 published proofs: all 47 broken proofs rejected, 43 of 44 valid proofs accepted. Its README says two proofs that broke the competition certificate rules fooled five and six of the ten systems, including GDV. The release is post-competition and not the entrant version scored in July. I found no organizer response or erratum.
- **named_deciding_body:** ProoVer organizers and panel, Julie Cailler and Simon Guilloud; competition oversight panel named in the proceedings.
- **decision:** Uphold official result, issue a scoring/ground-truth erratum, or clarify the rule so the two proofs are valid/invalid; decide treatment for the next annual edition.
- **decision_date:** Before the next ProoVer edition, expected by 2027-08-31; or earlier on GitHub. No 2027 page found.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"ProoVer 2026 competition page and proceedings","url":"https://proover-competition.github.io/competitions/2026/","publication_date":"event 2026-07-27; page accessed 2026-12-20","relevant_evidence":"Site calls ProoVer an annual competition for proof checkers; proceedings say the first edition was held 2026-07-27 at IJCAR/FLoC 2026 and left extension to future editions. Establishes recurring decision forum, not a fixed 2027 date."}
- **primary_sources_read:**
  - {"citation":"J. Cailler and S. Guilloud (eds.), Proceedings of the first Proof Verification Competition (ProoVer 2026)","url":"https://proover-competition.github.io/assets/ProoVer2026_proceedings.pdf","date":"event 2026-07-27; proceedings accessed 2026-12-20","what_it_establishes":"Eight regular and two demonstration checkers; 30 s per proof; specified rules for skolemization, negated conjecture, axioms and conjecture; scoring +2 bad, +1 good, 0 give up, -1 false reject, -10 false accept."}
  - {"citation":"CASC J13 / ProoVer 2026 Results Summary","url":"https://tptp.org/CASC/J13/WWWFiles/ResultsSummary.html","date":"accessed 2026-12-20","what_it_establishes":"Official Proof Verification scores: GAPT 111/138, VaLeaDate 98, Norgler 93, ProofCheck 75, ProofGuard 49, mrs-proover 47, PyCheck 41."}
  - {"citation":"ValueAchooMatthew/ProofGuard, README and v1.1 release","url":"https://github.com/ValueAchooMatthew/ProofGuard","date":"v1.1 release 2026-11-19; repository pushed through 2026-11-19","what_it_establishes":"Public allegation: v1.1 scores 137/138 on 91 proofs, rejects all 47 broken proofs and accepts 43/44 valid; two rule-breaking proofs fooled five and six of ten systems including GDV. Provides code and evidence for adjudication."}
- **closest_existing_work:** Official StarExec run and answer key; each entrant’s system description; ProofGuard 1.0’s official run and the later v1.1 release.
- **priority_and_novelty_assessment:** Very high time sensitivity and a crisp public dispute. The maintainer’s claim is already public, so novelty lies in neutral third-party adjudication, checking both allegedly bad proofs against the written rules, and quantifying the corrected ranking. Result either way is publishable as a competition-methodology note.
- **proposed_new_result:** A neutral audit of all 91 published proofs (maximum score 138): reconstruct the two disputed proofs, check every specified inference rule, run all available checkers in isolation, and publish either a corrected score table or a precise rebuttal identifying the rule misreading.
- **decision_changed:** Organizers correct labels and possibly rankings/rules, or the complaint is refuted and official scores stand.
- **data_and_inputs:** ProoVer 2026 ZIP from the official page; proceedings; StarExec outputs linked from TPTP; ProofGuard v1.1 binary/source and README.
- **cpu_feasibility:** High. Original runs were one CPU per checker, 30 s per proof. Replaying ten checkers on 91 proofs is bounded by about 8 CPU-hours worst case; auditing two proofs and rerunning ProofGuard is much less. Well within RAM/disk.
- **estimated_cpu_hours:** 5-20 CPU-hours.
- **main_risks:** Rules contain deliberate gaps and say entrants must decide edge cases; malformed may be a defensible interpretation rather than a wrong label; post-hoc v1.1 may use information unavailable in July; organizers may decline retroactive rescoring; independent rebuild of binary artifacts needed.
- **falsification_tests:** Show the two proofs satisfy every explicit rule; show ProofGuard’s 137 includes nondeterminism or leaked labels; show its verdicts do not reproduce from a clean build; show official scoring already applies an exception.
- **plausible_citing_communities:** automated theorem proving and proof checking; SAT/SMT proof certification; competition benchmarking and reproducible evaluation.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve only if the evidence package cannot be rebuilt or the two disputed proofs turn out to require no rule judgment; otherwise pursue immediately.
- **next_action:** Extract the two proof IDs and rule citations from the README, fetch the official ZIP and results CSV, and independently classify those two proofs.


## C2-04

- **candidate_id:** C2-04
- **domain:** software verification / witness validation competition
- **working_title:** SV-COMP 2026: are UAutomizer’s 11 wrong confirmations objective errors or voting artifacts?
- **contested_question:** At least one of the 11 C.Overall wrong confirmations attributed to UAutomizer in SV-COMP 2026 is actually a correct confirmation, because its label came from majority voting rather than an objective oracle.
- **current_belief_or_dispute:** Table 14 credits UAutomizer with 11 wrong confirmations in C.Overall while awarding it second place; subcategory counts are 3 in ReachSafety, 1 in NoOverflows, 6 in SoftwareSystems and 1 in ValidationCrafted. The report immediately states that correctness of many witnesses is determined by voting and the wrong-confirmation counts do not have to be completely objective. No adjudication of the 11 individual cases was found.
- **named_deciding_body:** SV-COMP organizers and jury, led by Dirk Beyer and Jan Strejcek.
- **decision:** Independently classify the 11 witnesses; correct scoring/validator labels if a majority-vote error is found; clarify voting rules for SV-COMP 2027.
- **decision_date:** 2027-04-30 (TACAS/SV-COMP 2027, Copenhagen; page currently shows April ??, 2027). Specific objection deadline not published.
- **date_confidence:** confirmed for next edition; estimated for adjudication timing.
- **decision_clock_primary_source:** {"title":"SV-COMP 2027","url":"https://sv-comp.sosy-lab.org/2027/","publication_date":"accessed 2026-12-20","relevant_evidence":"Announces TACAS 2027 in Copenhagen in April 2027, rules and benchmark deadlines through Jan 2027, results publication 2026-12-04 for the 2027 cycle. Establishes a dated annual decision forum."}
- **primary_sources_read:**
  - {"citation":"D. Beyer and J. Strejcek, Evaluating Software Verifiers for C, Java, and SV-LIB (SV-COMP 2026 report), TACAS 2026","url":"https://link.springer.com/chapter/10.1007/978-3-032-22749-2_23","date":"2026","what_it_establishes":"Table 14 counts and medalists; explicit caveat that voting makes wrong confirmations nonobjective."}
  - {"citation":"SV-COMP 2027 dates and rules pages","url":"https://sv-comp.sosy-lab.org/2027/rules.php","date":"accessed 2026-12-20","what_it_establishes":"2027 edition, rules largely continuing 2026, validation track and witness-format details; confirms active next cycle."}
- **closest_existing_work:** Official validation results and results archive; SV-COMP witness validation track since 2015/2023; the report’s own voting caveat.
- **priority_and_novelty_assessment:** Strong audit target: only 11 cases, named tool, explicit official admission of nonobjectivity. Novelty is a ground-truth adjudication, not another validator run. Even if all 11 stand, a reasoned oracle audit is useful.
- **proposed_new_result:** For each of the 11 cases, extract program, property, witness and vote, run at least two independent semantics-based checkers or manual proof inspection, and publish a table of objective labels, vote outcomes and corrected score.
- **decision_changed:** A single mislabeled case changes UAutomizer’s wrong-confirmation count and score; systematic errors challenge majority-vote ground truth and validator rankings.
- **data_and_inputs:** SV-COMP 2026 results/validation archive, SV-Benchmarks tasks and witness files, report Table 14, validators used in the run.
- **cpu_feasibility:** High. Eleven bounded verification tasks and witnesses are a small sample. Some C programs may be large, but witness checking is designed for minutes and can be parallelized; manual review is the bottleneck.
- **estimated_cpu_hours:** 4-16 CPU-hours.
- **main_risks:** Voting label may be objectively right in all 11; validator wrong may mean mismatch with a formal verdict rather than semantic wrongness; artifacts may be missing or non-reproducible; correction may not alter medals.
- **falsification_tests:** Produce a valid counterexample path for each supposed wrong confirmation; reproduce with a second validator; show report count includes duplicate category memberships rather than 11 distinct tasks.
- **plausible_citing_communities:** software verification and model checking; SMT/SAT-backed witness validation; benchmarking and research evaluation.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if the 11 task IDs cannot be recovered from the archive; a null result is still a short note, not a multi-week project.
- **next_action:** Pull the detailed validated-results CSV, isolate UAutomizer’s wrong-confirmation rows, deduplicate C.Overall against subcategories, and inspect two easiest witnesses.


## C2-05

- **candidate_id:** C2-05
- **domain:** SMT competition / scoring rules
- **working_title:** SMT-COMP 2025 retroactive exclusion of non-competitive logics
- **contested_question:** Excluding non-competitive logics from score computation retroactively changes SMT-COMP 2025 scores or rankings, and the published results should be recomputed under the organizers’ stated policy.
- **current_belief_or_dispute:** Issue 219, opened 2025-08-19 by organizer Martin Jonas, says non-competing divisions are excluded by rule, organizers decided non-competitive logics should be ignored similarly, and this will retroactively affect SMT-COMP 2025 results. The issue remained OPEN with updatedAt 2026-05-27 when checked. No corrected 2025 table or resolution was found on the issue page.
- **named_deciding_body:** SMT-COMP organizers and SMT Steering Committee.
- **decision:** Publish recalculated 2025 scores, or explain why no ranking changes and close the issue; encode the policy explicitly in later rules.
- **decision_date:** Before SMT-COMP 2027 results, expected around 2027-07-31; issue already overdue by one cycle.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"SMT-COMP issue 219","url":"https://github.com/SMT-COMP/smt-comp.github.io/issues/219","publication_date":"created 2025-08-19; updated 2026-05-27; OPEN at 2026-12-20","relevant_evidence":"Organizer-authored statement that the policy will retroactively affect 2025 results; unresolved issue supplies the live clock. Annual cadence corroborated by the 2026 site."}
- **primary_sources_read:**
  - {"citation":"SMT-COMP/smt-comp.github.io issue 219","url":"https://github.com/SMT-COMP/smt-comp.github.io/issues/219","date":"2025-08-19, updated 2026-05-27","what_it_establishes":"Exact policy statement, retroactivity admission, continuing open state."}
  - {"citation":"SMT-COMP 2026","url":"https://smt-comp.github.io/2026/","date":"accessed 2026-12-20; workshop 2026-07-24/25","what_it_establishes":"Annual competition under SMT Steering Committee, 2026 results and tracks; 2027 URL returned 404."}
- **closest_existing_work:** Official 2025/2026 processed result data; issue discussion; rules PDFs.
- **priority_and_novelty_assessment:** Concrete governance dispute with an explicit admission of retroactivity. If unrecomputed, a neutral reconstruction is valuable and cheap. Risk: issue may concern a narrow logic set with no podium effect, making novelty modest.
- **proposed_new_result:** Recompute 2025 scores from official per-benchmark data under both old and announced policies; identify every solver/division affected, publish corrected tables and a minimal rules patch for 2027.
- **decision_changed:** Corrected scores may change winners or acknowledgments and establish precedent for retroactive scoring.
- **data_and_inputs:** Processed SMT-COMP 2025 results on GitHub, benchmark logic metadata, scoring scripts, issue thread and rules.
- **cpu_feasibility:** High. This is data reduction and independent rescoring, not SMT solving; public processed data should fit disk/RAM. If raw execution traces must be rerun, feasibility drops.
- **estimated_cpu_hours:** 4-20 CPU-hours.
- **main_risks:** Issue resolved off-thread; policy has ambiguous edge cases; processed data omit needed metadata; no ranking changes; organizers may reject retroactivity.
- **falsification_tests:** Show no solver’s score changes after excluding non-competitive logics; show announced policy was already applied in published tables; find an explicit later closure or erratum.
- **plausible_citing_communities:** SMT solver research; automated reasoning competition governance; reproducible benchmarking.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **kill_or_shelve_reason:** Shelve if official 2025 data already show the exclusion or issue is closed as implemented; otherwise finish as a short reproducibility note.
- **next_action:** Fetch issue comments and processed 2025 data, reconstruct one affected division, and count changed scores before committing.


## C2-06

- **candidate_id:** C2-06
- **domain:** SAT competition benchmarks / certificate checking
- **working_title:** A 400-variable SAT Competition 2026 benchmark listed UNKNOWN
- **contested_question:** Benchmark vdwb_k6_n400.sanitized.cnf.xz, GBD ID 0757e47d262b75171c0040987e6d20ce, is satisfiable and its listed UNKNOWN status should be changed to SAT.
- **current_belief_or_dispute:** A public issue opened 2026-09-28 supplies a 400-bit assignment and says it satisfies all 31,600 clauses of the original sanitized CNF. The issue had zero comments and was open on scouting. I independently parsed the attached sanitized CNF and witness in memory: 400 variables, 31,600 clauses, zero unsatisfied clauses; flipping bit 2 unsatisfies exactly original clause 12954, matching the claim. This confirms package-internal consistency, not provenance against the frozen upstream hash.
- **named_deciding_body:** Global Benchmark Database maintainers and SAT Competition 2026 organizers.
- **decision:** Reclassify the benchmark as SAT or identify a provenance/hash defect in the evidence.
- **decision_date:** Rolling; expected by SAT 2027, 2027-07-05 to 2027-07-09, if not earlier.
- **date_confidence:** estimated for reclassification; SAT 2027 dates confirmed.
- **decision_clock_primary_source:** {"title":"SAT 2027","url":"http://satisfiability.org/SAT27/","publication_date":"accessed 2026-12-20","relevant_evidence":"SAT 2027 takes place 2027-07-05 to 09 in Barcelona; competition proposals due 2027-01-08. Establishes next annual community deadline, not a GBD ruling date."}
- **primary_sources_read:**
  - {"citation":"satcompetition/2026 issue 2, vdwb_k6_n400: verified SAT assignment for benchmark currently listed as UNKNOWN","url":"https://github.com/satcompetition/2026/issues/2","date":"created 2026-09-28; open, 0 comments at 2026-12-20","what_it_establishes":"Exact benchmark ID, claimed GBD status, assignment claim, evidence archive link, negative control, explicit nonclaim about W(2,6)."}
  - {"citation":"Public evidence archive attached to issue 2","url":"https://github.com/user-attachments/files/32775632/PUBLIC_SATCOMP26_VDWB_K6_N400_SAT_EVIDENCE_20260928.zip","date":"uploaded 2026-09-28; inspected in memory 2026-12-20","what_it_establishes":"Contains sanitized CNF, witness, verifier and provenance files; independent in-memory clause check passed 31600/31600 and negative control failed only clause 12954."}
- **closest_existing_work:** Issue author’s independent verifier and negative control; GBD status; SAT Competition benchmark records.
- **priority_and_novelty_assessment:** Very time-sensitive and decisive, but intellectually small. The substantive check has effectively been done during scouting. Best role is a transparent independent report plus upstream provenance verification, not a multi-week claim of new mathematics.
- **proposed_new_result:** A short reproducible adjudication note with frozen upstream hash, independent CNF parser/witness check, and merged GBD correction; optionally test whether any other UNKNOWN entries have simple certificates.
- **decision_changed:** GBD status becomes SAT; no competition score change unless the benchmark was used in a scoring track where classification mattered.
- **data_and_inputs:** 329 KB evidence ZIP, original xz CNF, witness, provenance, frozen repository commit.
- **cpu_feasibility:** Trivial: under one second of Python after download.
- **estimated_cpu_hours:** 0.01 CPU-hours.
- **main_risks:** Attachment is not the exact upstream benchmark; provenance hashes fail; benchmark status changed elsewhere; low novelty; author’s reduction to W(2,6) is irrelevant to the certificate claim.
- **falsification_tests:** Clause unsatisfied by witness; header/count mismatch; different SHA-256 from frozen upstream; evidence uses a weakened sanitization.
- **plausible_citing_communities:** SAT solving and benchmark curation; proof/certificate checking; combinatorial number theory only if the separate W(2,6) claim is pursued.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **kill_or_shelve_reason:** Low priority for a weeks-long research mission; retain as a quick-win benchmark-curation candidate.
- **next_action:** Verify frozen upstream hash and open a concise GBD pull request or comment.


## C2-07

- **candidate_id:** C2-07
- **domain:** verified compilation / formal methods / systems security
- **working_title:** CompCert Win64 XMM8-XMM15: does the theorem cover the ABI’s full-width preservation?
- **contested_question:** CompCert’s Win64 correctness guarantee covers full 128-bit preservation of callee-saved XMM8-XMM15 across calls, although release 3.18 only fixed their callee-save classification and current master still models them as 64-bit Tany64 values.
- **current_belief_or_dispute:** PR 584, prompted by a security report, fixed is_callee_save for XMM6 and XMM7 (and the merged code classifies X6-X15 as callee-save under Win64). Release 3.18 includes that bug fix. Current master still gives X8-X15 type Tany64, and the generic Tany64 floating-register store emits Pmovsd, a 64-bit store. Thus the likely full-width preservation bug is outside what the proof models, not disproved by the proof. I found no public follow-up fix or advisory. This is a scope/specification dispute as much as a code bug.
- **named_deciding_body:** CompCert maintainers, AbsInt/Inria.
- **decision:** Confirm and fix full-width save/restore, or document that only low 64 bits are in the verified model and adjust the security claim.
- **decision_date:** Rolling; expected in next release or advisory by 2027-06-30. No public deadline.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"CompCert PR 584 and release v3.18","url":"https://github.com/AbsInt/CompCert/pull/584","publication_date":"PR merged 2026-06-15; release 2026-08-30","relevant_evidence":"PR fixes callee-save classification; release notes call it a Win64 ABI fix. Current master source shows the remaining 64-bit type model. Establishes active maintenance and a recent partial fix."}
- **primary_sources_read:**
  - {"citation":"AbsInt/CompCert PR 584, x86 / Win64 ABI: fix inconsistency on callee-save XMM registers","url":"https://github.com/AbsInt/CompCert/pull/584","date":"created 2026-06-14; merged 2026-06-15","what_it_establishes":"XMM6/XMM7 were misclassified relative to Win64; code changed to treat callee-save registers consistently."}
  - {"citation":"CompCert v3.18 release","url":"https://github.com/AbsInt/CompCert/releases/tag/v3.18","date":"published 2026-08-30","what_it_establishes":"Classifier fix shipped; release also changes memory-model alignment and other proofs."}
  - {"citation":"CompCert master x86/Machregs.v, x86/Conventions1.v, x86/Asmgen.v","url":"https://raw.githubusercontent.com/AbsInt/CompCert/master/x86/Machregs.v","date":"master fetched 2026-12-20","what_it_establishes":"is_callee_save now true for X6-X15 under win64; mreg_type maps X8-X15 to Tany64; storeind for (Tany64, FR r) uses Pmovsd_mf_a. Confirms remaining 64-bit model."}
- **closest_existing_work:** PR 584 and v3.18 release; CompCert correctness theorem and ABI model; security researcher’s original report, not independently fetched.
- **priority_and_novelty_assessment:** High practical and formal-methods value. The classifier issue is fixed and public; the full-width model consequence and a reproducible end-to-end miscompilation were not found fixed or documented. Novel result can be a precise counterexample plus proof-scope theorem.
- **proposed_new_result:** A minimal Win64 C/assembly program where a callee changes the upper 64 bits of XMM8-XMM15 across a CompCert-compiled call; generated assembly and execution showing corruption; a formal statement of what CompCert proves about those registers; and a reviewed patch or documented limitation.
- **decision_changed:** Maintainers patch model/code or issue advisory; or the behavior is declared outside the contract, forcing precise documentation.
- **data_and_inputs:** CompCert source/toolchain, Win64 ABI, Coq proofs and extracted compiler, small test programs, emulator or Windows runner.
- **cpu_feasibility:** Good on 8 cores/16 GB, though building CompCert/Coq may take time and memory. Cross-compilation and a small Wine/Windows test harness are possible; no GPU. Formal proof edit may exceed weeks, but reproducing and localizing is feasible.
- **estimated_cpu_hours:** 4-12 CPU-hours for build, reproducer and source/proof tracing; proof patch extra.
- **main_risks:** Win64 ABI may define only low 64 bits in CompCert’s C model or manual may already disclaim; register allocator may avoid the pattern; 16 GB may be tight for Coq build; security severity may be limited.
- **falsification_tests:** Run under current v3.18 and observe no corruption because compiler spills 128 bits elsewhere; locate an existing documented ABI carve-out; show Tany64 float registers are never assigned X8-X15; find an unmerged fix.
- **plausible_citing_communities:** verified compilation and formal semantics; systems security and compiler correctness; OS/ABI and low-level verification.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if manual already explicitly excludes upper lanes and maintainers decline change; still useful as a scope note, not a vulnerability.
- **next_action:** Read CompCert Win64 documentation and PR discussion, build v3.18 with a tiny XMM8 live-range test, and diff generated save/restore widths.


## C2-08

- **candidate_id:** C2-08
- **domain:** Ramsey theory / computer-assisted combinatorics
- **working_title:** Auditing Courties’ multicolour Ramsey Atlas v25 and its conditional record bounds
- **contested_question:** Atlas v25’s headline lower bounds, especially R_7(5)>=4,537,050 and the large R(5,5,5,5,5) bound, are valid new records despite reliance on unexhaustive composition theorems and admitted hand-copying risk.
- **current_belief_or_dispute:** The README dated November 2026 reports Atlas v25 on 2026-11-30 with 691 atoms and 531 rows raised. Seven of the original nine headline colourings were exhaustively checked; the two largest rest on Rowley’s composition theorem and are called conditional by the author. Version 24 corrected two published seed values after notification by Rowley: R(8,8,8)>=6534 not 7174, and R(3,10,10)>=2481 not 2841. README explicitly warns that values were copied by hand, literature search was not exhaustive, and results are not peer reviewed. Kremer’s 2026-12-11 preprint now claims R(8,8,8)>=6772 and R(4,4,6)>=207, above Atlas v25’s 6534 and 204, sharpening the cross-atlas dispute.
- **named_deciding_body:** Julien Courties as repository maintainer and issuers of corrections; Stanislaw Radziszowski as maintainer of Small Ramsey Numbers survey for incorporation.
- **decision:** Independently accept or correct each headline/Atlas row; credit prior work; decide whether conditional rows count as proved records.
- **decision_date:** Rolling version updates; expected next surveyed revision by 2027-06-30. No fixed date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"Nine new lower bounds for multicolour classical Ramsey numbers, and an Atlas of lower bounds","url":"https://raw.githubusercontent.com/JuloJC/multicolour-ramsey-numbers/main/README.md","publication_date":"README dated November 2026; Atlas v25 dated 2026-11-30; accessed 2026-12-20","relevant_evidence":"Records versions 23-25 dated 2026-11-29/30, corrections, explicit request to open issues, and admitted non-peer-reviewed/conditional claims. Establishes fast rolling decision clock."}
- **primary_sources_read:**
  - {"citation":"Julien Courties, multicolour-ramsey-numbers README, Atlas v25","url":"https://github.com/JuloJC/multicolour-ramsey-numbers","date":"2026-11-30; accessed 2026-12-20","what_it_establishes":"Headline and current bounds, verification commands, exhaustive vs theorem-certified distinction, v24 corrections, hand-copy warning, lack of peer review."}
  - {"citation":"Chance Kremer, Explicit lower bounds for 22 classical Ramsey numbers, Zenodo v1.1","url":"https://zenodo.org/records/25099774","date":"published 2026-12-11","what_it_establishes":"Competing claims including R(8,8,8)>=6772 and R(4,4,6)>=207; priority review pending."}
- **closest_existing_work:** Courties’ own Python/C++ verifiers, Lean composition lemmas, Atlas history; Rowley templates; Radziszowski survey; Kremer’s competing certificates.
- **priority_and_novelty_assessment:** Excellent combination of active records, admitted uncertainty and tiny certificates. Re-running the author’s verifier is low novelty; independent theorem checking, reconstruction of conditional bounds, and cross-atlas priority audit are novel and timely.
- **proposed_new_result:** An independent certificate checker and proof audit for the largest headline bounds; a line-by-line formalization of Rowley’s template conditions used; and a reconciled table with Kremer’s newer claims, flagging every conditional or prior-known row.
- **decision_changed:** Confirms or retracts Atlas records; corrects priority; could raise R(8,8,8) and R(4,4,6) again if Kremer certificates survive.
- **data_and_inputs:** Repository records, templates, atoms, 6,426-row Atlas, Lean lemmas, Rowley papers; Kremer’s 847 KB supplement.
- **cpu_feasibility:** Good for checking listed colorings: author reports about 10-30 s for several exhaustive certificates and 1,361 s one-core for the first five-colour bound. The 4.3-million-vertex seven-colour claim cannot be exhausted and needs proof checking. Formalizing the composition theorem is the expensive part.
- **estimated_cpu_hours:** 20-100 CPU-hours for certificate and theorem audit; formal Lean proof could exceed that.
- **main_risks:** Errors in templates or copied seeds; theorem conditions misread; enormous instances hide an encoding error; rapid version churn makes report stale; priority cannot be settled by computation alone.
- **falsification_tests:** Reconstruct a clique of a forbidden size in a claimed coloring; find a template failing a condition on the required window; show a large bound needs a stronger theorem than cited; find a prior publication for a claimed new bound.
- **plausible_citing_communities:** Ramsey theory and extremal combinatorics; SAT and combinatorial search; proof assistants/formalized mathematics.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Do not attempt broad Atlas revalidation blindly; focus on the nine headline bounds and cross-atlas conflicts. Shelve if independent theorem audit is infeasible in the window.
- **next_action:** Verify the nine current headline certificates with a fresh checker, then inspect the exact Rowley theorem and the two conditional largest constructions.


## C2-09

- **candidate_id:** C2-09
- **domain:** extremal combinatorics / spectral graph theory / AI-assisted proof
- **working_title:** Testing the two new spectral Chvatal conjectures H and I
- **contested_question:** The weighted Hoffman bound and the inertia bound are both tight for every finite downset, as Ellis, Filmus and Friedgut conjecture after testing thousands of structured and random examples.
- **current_belief_or_dispute:** Three preprints in September-October 2026 claim Chvatal’s conjecture. EFG’s v3 (2026-10-22) also proposes Conjecture H (weighted Hoffman bound tight for every downset) and Conjecture I (inertia bound tight for every downset). They say both held on every tested family, but neither new proof produces a certifying matrix and no proof of H/I is supplied. This is explicitly open, independently of the dispute over acceptance of the main theorem.
- **named_deciding_body:** EFG authors and journal referees; extremal-combinatorics community.
- **decision:** Produce a counterexample for small n or accept/prove H and I; clarify status in the published version.
- **decision_date:** Rolling; expected by 2027-06-30. No scheduled verdict.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"D. Ellis, Y. Filmus, E. Friedgut, Chvatal’s conjecture: a proof from The Book, arXiv:2609.28404v3","url":"https://arxiv.org/abs/2609.28404v3","publication_date":"v1 2026-09-23; v3 2026-10-22","relevant_evidence":"Section 5 explicitly labels H and I as conjectures motivated by extensive numerical experiments; paper is a fresh preprint with no journal reference established."}
- **primary_sources_read:**
  - {"citation":"D. Ellis, Y. Filmus, E. Friedgut, Chvatal’s conjecture: a proof from The Book, v3","url":"https://arxiv.org/html/2609.28404v3","date":"2026-10-22","what_it_establishes":"Exact H/I statements, thousands of tests, lack of certifying matrices, AI-use chronology, open conjectures."}
  - {"citation":"F. Chang, H. Liu, M. Liu, A proof of Chvatal’s conjecture via a sharp correlation inequality","url":"https://arxiv.org/abs/2609.19123","date":"submitted 2026-09-16","what_it_establishes":"Independent claimed proof via a correlation inequality; supplies context and competing proof route."}
- **closest_existing_work:** EFG numerical experiments; CLL correlation proof; Kwan-Wigderson on inertia-bound looseness and Ihringer comparisons cited by EFG.
- **priority_and_novelty_assessment:** High-upside open finite conjectures from leaders in the area, but peripheral to the main now-claimed theorem. A small counterexample would be a clean novel result; exhaustive noncounterexamples only give bounded evidence. Must not overstate as settling Chvatal’s conjecture.
- **proposed_new_result:** A verified exhaustive search over all downsets through n=6 (or a stronger SAT/symmetry-reduced subset if feasible), exact rational or certified floating-point spectral bounds, and either a counterexample to H/I or a reproducible bounded verification dataset.
- **decision_changed:** Counterexample refutes a newly proposed conjecture and forces revision of EFG Section 5; no counterexample narrows the search frontier.
- **data_and_inputs:** Definitions of downset Kneser graph, weighted Hoffman bound, inertia bound; generated downsets; numerical eigendecompositions; exact verification for candidate counterexamples.
- **cpu_feasibility:** Uncertain. n<=5 has only 7,581 downsets and is easy. n=6 has about 7.83 million downsets; sparse eigencomputations on up to 64-vertex graphs are plausible but may exceed weeks. A counterexample found earlier by random/structured/SAT search is the efficient path. Checking a candidate counterexample is cheap.
- **estimated_cpu_hours:** 30-120 CPU-hours for exhaustive n<=6 engineering; potentially much more; targeted search 5-30.
- **main_risks:** No counterexample exists; exhaustive n=6 does not prove the universal statement; numerical eigenvalue errors; graph definitions including loops/empty set mishandled; low relevance relative to main proof; literature moves fast.
- **falsification_tests:** Check candidate counterexample in exact arithmetic and recompute both sides; reproduce EFG’s claimed tests on all downsets n<=4; independently derive Kneser graph adjacency including loop convention.
- **plausible_citing_communities:** extremal and spectral combinatorics; Boolean function analysis; formal/computer-assisted mathematics.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: uncertain, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if no counterexample appears in structured/random search and exhaustive n=6 runtime exceeds budget. Do not spend weeks merely re-testing thousands of examples.
- **next_action:** Implement exact definitions, reproduce n<=4 exhaustively, then run structured/random n=5-7 search before considering n=6 enumeration.


## C2-10

- **candidate_id:** C2-10
- **domain:** complexity theory / fine-grained algorithms / AI-assisted proof
- **working_title:** Does OpenAI’s claimed subexponential #k-SAT algorithm actually refute ETH?
- **contested_question:** OpenAI’s deterministic #k-SAT algorithm proves a genuine uniform subexponential-time refutation of ETH, rather than only an asymptotic statement whose certified constants give no speedup over brute force at any realizable bounded-density input size.
- **current_belief_or_dispute:** OpenAI posted The Exponential Time Hypothesis is False (PDF dated 2026-10-17, revised 2026-10-25; public release 2026-10-26). It claims deterministic exact counting in 2^{O_k(n log log n / sqrt(log n))}. Impagliazzo, Paturi and Williams explicitly say their involvement is not certification and organize community examination. Dias and Lima (arXiv:2611.00517, 2026-10-31) do not claim a refutation; they show that with constants extracted from the tensor-contraction proof, the certified bound stays above 2^n unless log2(n+m)>10^9, and give other cost-model lower limits. The correctness of the full proof remains under review.
- **named_deciding_body:** OpenAI and its external academic shepherds; the theoretical computer science community for acceptance.
- **decision:** Certify the proof, identify a gap, or accept only weaker bounds; clarify whether headline ETH refutation follows.
- **decision_date:** Community examination active October-November 2026; expected by 2027-06-30, possibly much sooner. No final verdict date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"Working with academic communities to build scientific understanding / The Exponential Time Hypothesis is False","url":"https://openai.com/index/building-scientific-understanding-with-academic-communities/","publication_date":"2026-10-26; paper revised 2026-10-25","relevant_evidence":"Official release explicitly calls manuscripts raw research data and describes an external shepherd group for the CS result. Establishes an active, time-sensitive review process."}
- **primary_sources_read:**
  - {"citation":"OpenAI, The Exponential Time Hypothesis is False","url":"https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf","date":"dated 2026-10-17, revised 2026-10-25","what_it_establishes":"Theorem 1.1 deterministic counting bounds, rational interpolation weaker exponent, tensor-contraction claim in Appendix D, 64-page manuscript."}
  - {"citation":"R. Impagliazzo, R. Paturi, R. Williams, ETH Refutation: Examination and Discussion","url":"https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/","date":"2026-10-26","what_it_establishes":"Shepherds say involvement is not certification; task is establish correctness or limitations; repository and feedback process."}
  - {"citation":"F. Dias and Y. Lima, Limits and Constants of OpenAI’s Claimed ETH Refutation","url":"https://arxiv.org/abs/2611.00517","date":"submitted 2026-10-31","what_it_establishes":"Constant extraction and cost-model critique; states no certified speedup for bounded-density inputs unless log2(n+m)>10^9 and other asymptotic lower limits."}
- **closest_existing_work:** OpenAI manuscript; shepherd repository and blog; Dias-Lima constants; independent formalization/replication posts linked from blog, not individually audited here.
- **priority_and_novelty_assessment:** Highest potential impact in the set. Most low-hanging exposition and constant criticism is already being done publicly, so novelty must be a specific machine-checked lemma, independent implementation of a finite identity, or precise gap. Broad proof validation is not a solo weeks project without an existing formalization.
- **proposed_new_result:** A machine-checked audit of one load-bearing finite tensor/interpolation identity or constant, a clean counterexample to a stated lemma if one exists, or an exact resource calculation explaining which theorem can be salvaged. Do not claim to refute or certify the entire result without checking the chain.
- **decision_changed:** A found gap withdraws or narrows the ETH claim; independent finite verification and formalization raises confidence but may not settle the whole paper.
- **data_and_inputs:** 64-page PDF, any source/formalization in OpenAI repository, shepherd notes, Dias-Lima calculations and experiments.
- **cpu_feasibility:** Uncertain to low for a full verdict. Exact symbolic verification of small tensor contractions and constant extraction is CPU-feasible. Formalizing 64 pages of new mathematics in weeks is not. No complete Lean formalization was verified in scouting.
- **estimated_cpu_hours:** 40-200 CPU-hours for a narrow audit; full proof certification likely person-months and outside budget.
- **main_risks:** Scope too large; asymptotic proof not falsifiable by finite testing; existing follow-up already covers constants; AI-generated proof may have a subtle quantifier/characteristic issue; reputational risk from overclaiming.
- **falsification_tests:** Formal check finds a false finite lemma; independent exact arithmetic contradicts a tensor identity; theorem constant fails for a small admissible parameter; reduction does not preserve counts or deterministic time.
- **plausible_citing_communities:** fine-grained complexity and SAT algorithms; algebraic complexity/tensor rank; proof assistants and AI-for-math evaluation.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: uncertain, G3: uncertain, G4: pass}
- **kill_or_shelve_reason:** Shelve full verification. Proceed only if a specific small formalizable lemma and existing Lean skeleton are located.
- **next_action:** Inspect OpenAI repository for formalization/source, choose one finite Appendix D identity, and time an exact checker before committing.


## C2-11

- **candidate_id:** C2-11
- **domain:** Ramsey theory / machine-checked proof / CNF encoding
- **working_title:** R(F4,F5)=22: independently auditing the missing 63 GB certificate chain
- **contested_question:** Murakami’s v2 proof establishes R(F4,F5)=22, not merely the CNF UNSAT claims, even though the roughly 63 GB LRAT proofs were not archived and the encoding audit was performed inside the same AI-assisted project.
- **current_belief_or_dispute:** Zenodo v2 (2026-11-03) claims four values including R(F4,F5)=22. It explicitly corrects v1: the lower bound R(F4,F5)>=22 was already known from Zhang-Broersma-Chen 2015; only the upper bound direction was new. It says proofs were checked with cake_lpr, LRAT files are omitted due to about 63 GB, and can be regenerated. Data archive is 26 MB and contains formulas, generators, logs, checkers and checksums. Not peer reviewed.
- **named_deciding_body:** Author Yuichi Murakami and journal referees; Radziszowski survey for incorporation.
- **decision:** Independently validate encoding plus proof, accept R(F4,F5)=22 and priority correction, or identify an encoding/regeneration defect.
- **decision_date:** Rolling; expected by 2027-06-30. No scheduled refereeing date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"Y. Murakami, Four new values of small Ramsey numbers..., Zenodo v2","url":"https://zenodo.org/records/23902938","publication_date":"published 2026-11-03","what_it_establishes":"v2 correction, claimed four values, explicit not-peer-reviewed status and 63 GB omitted LRAT proofs."}
- **primary_sources_read:**
  - {"citation":"Y. Murakami, Four new values of small Ramsey numbers: R(F3,F5)=21, R(F4,F5)=22, R(K3,3,K3,4)=19 and R(K2,4,K3,5)=19, v2","url":"https://zenodo.org/records/23902938","date":"2026-11-03","what_it_establishes":"Values, prior-art correction, 26.0 MB data archive, omitted proof size, cake_lpr logs, non-peer-reviewed disclaimer."}
- **closest_existing_work:** Zhang-Broersma-Chen lower-bound construction; author’s cake_lpr checks and CNF audit; earlier R(F4,F4)=18 note; Radziszowski survey.
- **priority_and_novelty_assessment:** Valuable because a central artifact is intentionally absent and the project acknowledges non-independence. Novel contribution is an independently written encoding checker and streamed proof regeneration. The headline value is already claimed, so priority novelty is low.
- **proposed_new_result:** Independently derive the graph-to-CNF constraints, verify every symmetry-breaking clause is sound, regenerate LRAT proofs streaming to two checkers, and publish a signed manifest and any corrected attribution.
- **decision_changed:** Confirms the value enters surveys; a CNF or proof failure removes the new upper bound and leaves the older known lower-bound status.
- **data_and_inputs:** 26 MB Zenodo data archive, cake_lpr and proof generators, graph definitions, SAT solver versions, up to about 63 GB streamed proof output.
- **cpu_feasibility:** Plausible but nontrivial. Proof generation and checking may take tens of CPU-hours; stream through disk so the 60 GB limit is not exceeded. 16 GB RAM should suffice if generator streams. Re-solving 22-vertex cases may be expensive, so first rely on deterministic regeneration plus checking.
- **estimated_cpu_hours:** 50-150 CPU-hours.
- **main_risks:** Solver nondeterminism prevents byte-identical regeneration; streaming logs too large; encoding symmetry break unsound; shared AI-assisted semantic blind spot; prior literature correction incomplete.
- **falsification_tests:** Generate a counterexample coloring on 21 vertices for the critical pair; find a clause not implied by no-monochromatic-K4/K5; LRAT checker rejects a regenerated proof; deterministic generator differs from manifest.
- **plausible_citing_communities:** Ramsey theory and extremal graph theory; certified SAT and proof logging; formal verification of combinatorial reductions.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if proof regeneration needs more than 60 GB despite streaming or >$20 compute. Start with one small subcase to measure cost.
- **next_action:** Download 26 MB archive, inspect generator and LRAT streaming interface, regenerate one smallest claimed proof and verify checksums.


## C2-12

- **candidate_id:** C2-12
- **domain:** design theory / Hadamard matrices / computational construction
- **working_title:** Is 3452 the true smallest unresolved Hadamard order, and can structured search settle it?
- **contested_question:** After the 2026 burst of constructions, order 3452 is the smallest unresolved Hadamard order and all 61 orders below 10,000 on Egan-Kotsireas-London-O Cathain’s list still lack a known matrix.
- **current_belief_or_dispute:** The v3 preprint (updated 2026-12-13) verifies twelve August 2026 announcements below 2000, reports sixteen additional orders constructed by the authors, lists 61 unknown orders below 10,000, and states the smallest open order is now 3452=4*863. Earlier in 2026 the smallest open order was 668. The open-order list changes rapidly, and unknown is a literature/database status, not a nonexistence theorem.
- **named_deciding_body:** Authors and journal referees; maintainers of Hadamard existence tables.
- **decision:** Validate list, construct order 3452 or another listed order, or identify a missed published construction that changes the frontier.
- **decision_date:** Rolling; expected by 2027-06-30. No scheduled review date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"R. Egan, I. Kotsireas, S. London, P. O Cathain, Recent progress in the construction of Hadamard matrices, arXiv:2610.27175v3","url":"https://arxiv.org/abs/2610.27175v3","publication_date":"v1 2026-10-19; v3 2026-12-13","what_it_establishes":"Active survey, 61 unknown orders, smallest open 3452, many late-2026 references; demonstrates rapid update cadence."}
- **primary_sources_read:**
  - {"citation":"Egan et al., Recent progress in the construction of Hadamard matrices, v3","url":"https://arxiv.org/html/2610.27175v3","date":"2026-12-13","what_it_establishes":"Verification of twelve announced matrices, sixteen new constructions, list of 61 unknown orders below 10000, smallest open 3452, references to Dec 2026 constructions."}
- **closest_existing_work:** Alpoege-Voinov-Reynolds-Haertle August 2026 matrices; Hanson and other Dec 2026 records cited by Egan et al.; earlier surveys.
- **priority_and_novelty_assessment:** Verifying matrices is trivial and already done by authors. Novel high-value result is constructing a matrix at 3452 or finding a missed construction. A pure literature/table audit is useful but incremental.
- **proposed_new_result:** Independent verifier for every listed matrix plus a targeted search in structured families (Williamson, Goethals-Seidel, Paley-related, bordered constructions) at 3452; any found matrix resets the smallest-open status.
- **decision_changed:** A valid order-3452 matrix changes the smallest unresolved order to the next entry; a missed published matrix changes the table without new construction.
- **data_and_inputs:** Matrices and references linked by Egan et al., Hadamard verification code, constructions for structured families, order-3452 parameters.
- **cpu_feasibility:** Verification of 28 matrices is seconds. Finding 3452 is an open search with unknown difficulty; structured SAT/backtracking may fit weeks on 8 cores or may fail completely. Exhaustive nonexistence is far out of reach.
- **estimated_cpu_hours:** 0.2 for verification; 20-100 CPU-hours for a focused structured search, success uncertain.
- **main_risks:** 3452 may be solved during the project; target families may be empty; no certificate unless matrix found; literature lag makes status claims fragile.
- **falsification_tests:** Verify all claimed new matrices; find a published order-3452 matrix omitted by the survey; check whether a claimed construction is only equivalent to a known order.
- **plausible_citing_communities:** combinatorial design and Hadamard matrices; SAT/constraint solving and algebraic construction; coding theory/signal processing applications.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: uncertain, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve unless structured-family search has credible prior evidence; verification alone is too small.
- **next_action:** Independently verify the 28 matrices, inspect which construction families remain viable at 3452, and run a short pilot SAT/backtracking search.


## C2-13

- **candidate_id:** C2-13
- **domain:** coding theory / covering codes / semidefinite programming certificates
- **working_title:** Independent exact re-verification of 58 rational-dual covering-code bounds
- **contested_question:** The 58 improved lower bounds on K_q(n,R) for 6<=q<=21 are valid rational-dual certificates for the intended Gijswijt-Polak relaxation, not artifacts shared by one AI-generated SDP and checker pipeline.
- **current_belief_or_dispute:** Marosi’s v3 preprint (updated 2026-09-02) claims 83 improvements in 82 distinct cells: 25 upper bounds from codes and 58 lower bounds from exact rational dual certificates. The author says every certificate is checked by a standalone exact-arithmetic checker and no floating point is trusted. Software was AI-generated under author direction. No public refutation was found, but no independent human group or journal verification was located.
- **named_deciding_body:** Author and journal referees; coding-theory tables maintainers.
- **decision:** Validate or refute the certificates and codes; accept table updates.
- **decision_date:** Rolling; expected by 2027-06-30. No fixed date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"M. Marosi, New upper and lower bounds on covering codes K_q(n,R) for alphabets of size 5 <= q <= 21, arXiv:2608.19872v3","url":"https://arxiv.org/abs/2608.19872v3","publication_date":"v1 2026-08-20; v3 2026-09-02","what_it_establishes":"Fresh unrefereed claim with machine-readable artifacts and exact checker; no later independent validation located."}
- **primary_sources_read:**
  - {"citation":"Mark Marosi, New upper and lower bounds on covering codes..., v3","url":"https://arxiv.org/abs/2608.19872v3","date":"2026-09-02","what_it_establishes":"25 improved upper bounds, 58 improved lower bounds, rational dual certificates, standalone exact checker, AI-use disclosure."}
  - {"citation":"Marosi, article HTML, verification sections","url":"https://arxiv.org/html/2608.19872v3","date":"accessed 2026-12-20","what_it_establishes":"Codes checked by four methods; 26 codes and 58 certificates in ancillary files; exact checker rebuilds program from (q,n,R); one AI-assisted pipeline."}
- **closest_existing_work:** Gijswijt-Polak SDP hierarchy; Keri tables and post-2011 literature; author’s checkers verify_cov.py, verify_independent.py, certify.py.
- **priority_and_novelty_assessment:** Strong reproducibility target because exact arithmetic lowers trust barriers, but authors already supply multiple checks. Novelty is genuinely independent derivation of the SDP dual and objective mapping, which can catch shared modeling errors. Null result is incremental.
- **proposed_new_result:** A from-scratch exact rational checker derived from the published SDP, not author code; verify all 58 dual objectives and all 26 code coverage claims; publish discrepancy report or independent certificate bundle.
- **decision_changed:** Any invalid certificate retracts that bound; all valid strengthens table entries and reproducibility.
- **data_and_inputs:** arXiv ancillary codes/certificates/checkers; GitHub Mapika/coldcase source; definition of K_q(n,R); Gijswijt-Polak program.
- **cpu_feasibility:** Checking coverage of small codes is easy. Exact rational verification of 58 matrices may take minutes to hours. Rebuilding the SDP derivation independently is mathematically heavy but CPU-light. 16 GB likely enough; certificate sizes should be checked first.
- **estimated_cpu_hours:** 30-100 CPU-hours including independent derivation and implementation.
- **main_risks:** No errors exist; shared misreading by verifier and author; exact matrices huge; one preprint moves target; result has limited audience outside coding theory.
- **falsification_tests:** Rational dual violates a constraint; objective differs from reported bound; a codeword fails to cover some q-ary word; reconstructed program differs from the claimed relaxation.
- **plausible_citing_communities:** coding theory and covering codes; semidefinite optimization/certification; reproducible computer-assisted mathematics.
- **gate_status_guesses:** {G0: uncertain, G1: uncertain, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Shelve if independent SDP derivation exceeds the window; checking only with author code adds little.
- **next_action:** Inspect ancillary file sizes and one certificate, reproduce one lower bound with a tiny independent rational checker, then estimate all 58.


## C2-14

- **candidate_id:** C2-14
- **domain:** Ramsey theory / certificate verification / priority dispute
- **working_title:** Adjudicating Kremer’s 22 Ramsey lower bounds against the Courties Atlas
- **contested_question:** Kremer’s 22 finite certificates establish the stated new lower bounds, including R(8,8,8)>=6772 and R(4,4,6)>=207 that exceed Courties’ Atlas v25 values, and merit priority as records.
- **current_belief_or_dispute:** Zenodo v1.1 dated 2026-12-11 gives 22 certificates: eleven two-colour and eleven three-colour bounds, including R(4,4,6)>=207, R(6,15)>=403, R(3,7,7)>=708, R(3,9,9)>=1968, R(8,8,8)>=6772 and larger entries. It says two project checkers verified all 22 and explicitly says independent review of record priority is pending. Courties’ Atlas v25 dated 2026-11-30 lists R(4,4,6)>=204 and, after v24 corrections, R(8,8,8)>=6534. Kremer’s later claims exceed both. This is a concrete cross-record conflict, though not evidence either certificate is wrong.
- **named_deciding_body:** Independent Ramsey-record reviewers and Radziszowski survey; Zenodo priority review mechanism is asserted but its identity/deadline is not stated.
- **decision:** Independently verify certificates, determine which improve on all prior published bounds, and assign/correct priority.
- **decision_date:** Pending at publication; expected by 2027-06-30. No scheduled date.
- **date_confidence:** estimated.
- **decision_clock_primary_source:** {"title":"C. Kremer, Explicit lower bounds for 22 classical Ramsey numbers, Zenodo v1.1","url":"https://zenodo.org/records/25099774","publication_date":"published 2026-12-11","relevant_evidence":"Explicit statement Independent review of record priority is pending; 847.2 KB supplement, two project checkers. Establishes live priority dispute and tiny verification target."}
- **primary_sources_read:**
  - {"citation":"Chance Kremer, Explicit lower bounds for 22 classical Ramsey numbers, v1.1","url":"https://zenodo.org/records/25099774","date":"2026-12-11","what_it_establishes":"22 certificate claims, two checkers, pending priority review, supplementary archive size."}
  - {"citation":"Julien Courties, Atlas v25 README","url":"https://github.com/JuloJC/multicolour-ramsey-numbers","date":"2026-11-30","what_it_establishes":"Competing values and v24 corrections; R(8,8,8)>=6534 and R(4,4,6)>=204 provide concrete comparators."}
- **closest_existing_work:** Kremer’s two in-project checkers; Courties’ repository and Atlas; Radziszowski rev.18; older constructions cited in both.
- **priority_and_novelty_assessment:** Best effort-to-impact ratio in the set: 847 KB of certificates, explicit pending priority, direct competing values. Verification is easy; novel contribution is an independent crosswalk of claims and proof of which values supersede which.
- **proposed_new_result:** Independent checker with clique enumeration in C/Python, full 22-row before/after table against Atlas v25 and earlier literature, and corrected priority statement for at least the six named headline bounds.
- **decision_changed:** Valid new certificates raise records and priority; invalid or already-known certificates are removed from the claim list.
- **data_and_inputs:** 847.2 KB Zenodo supplement, verification code, 14 graph files, other colorings encoded in text; Courties records and Atlas CSV.
- **cpu_feasibility:** Very high. 22 certificates up to order tens of thousands; structured certificate verification may range seconds to hours, but supplement was designed for replay and fits 1 MB. Memory trivial.
- **estimated_cpu_hours:** 0.5-5 CPU-hours.
- **main_risks:** Some values already published; priority not resolvable from computation alone; exact certificate interpretation for huge orders; records move rapidly.
- **falsification_tests:** Clique finder detects forbidden monochromatic clique; certificate does not reconstruct claimed order; earlier publication found for a claimed new bound; Courties or another source already lists equal/higher value.
- **plausible_citing_communities:** Ramsey theory; SAT/combinatorial search; open-benchmark verification and research-priority metadata.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **kill_or_shelve_reason:** Low risk; shelve only if the supplement is withdrawn or every claim is already documented elsewhere. Otherwise execute as a rapid audit.
- **next_action:** Download supplement, run neither supplied checker initially, write an independent clique verifier, then produce the 22-row crosswalk.

---

## Cross-cutting observations

- Confirmed calendar clocks are strongest at SV-COMP/SAT; other mathematical claims use rolling GitHub/Zenodo updates or annual community review. Several G0 calls are therefore uncertain by design rather than hidden.
- The best solo strategy is **proof/certificate adjudication**, not new exhaustive searches: S(13), Petersen, R(F4,F5), and the Ramsey atlases already supply finite artifacts; independent semantics and priority are the scarce goods.
- Competition disputes C2-03 through C2-05 can yield outcomes in days and are robust to a null result because a careful audit itself is useful.
- Avoid overclaiming minimum values: the Petersen author does not claim 112 is minimal; Hadamard smallest open is a knowledge-state claim; ETH constants critique is not a refutation.
