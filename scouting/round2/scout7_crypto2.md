# ROLE A scouting dossier, round 2: cryptography, security, protocols

Scout date: 2026-12-20. Scope: contested quantitative claims with a standards or deployment decision inside 12 months. Primary pages were fetched directly on 2026-12-20 unless marked search-index or secondary. ePrint dates are archive received/approved dates. No experiment was run: CPU hours are estimates. Round-1 dossiers already cover hybrid KEMs, VDAF, MAYO2, SQIsign and Li-Tao; this round adds the fresh TRIKE dispute and Ethereum Orbit, updates the earlier files, and grades the clock strictly.

## Top three, ranked for a 12-month mission

1. **S7-01 TRIKE, NGCC round one.** Best combination of a dated external decision (June 2027), a fresh December disclosure, a public author response, and a cheap reproduction path. The unresolved part is narrower than the headline: DFR failure is acknowledged; full key recovery against the submitted TRIKE-2 is not established.
2. **S7-02 Ethereum PQ Orbit.** Best consensus/protocol opportunity. A named governance venue is choosing between PQ Gasper and PQ Orbit for Izar, with H1 2027 as the public target. The EIP itself asks for the decisive measurement: actual core stake and slashable ETH before scheduling. It is an open quantitative design question, not a two-sided scientific controversy.
3. **S7-03 BBRv3 coexistence.** Most explicit contested quantitative disagreement: bounded coexistence is designed in, major large-BDP coexistence changes are out of scope, and the minutes record calls for harm measurement. CPU simulation is decisive in principle. It ranks below the first two because no WGLC date is fixed and an Experimental RFC may publish with the limitation disclosed.

**Strongest rejection argument:** none is 10/10. TRIKE's DFR breach is already acknowledged and the full attack cannot be run on real parameters on a CPU budget. Orbit is not genuinely contested and may lose to PQ Gasper. BBR lacks a dated decision and may standardize the limitation rather than remove it. MAYO/SQIsign have deeper scientific disputes but fail the 12-month clock.

---

## S7-01

- **candidate_id:** S7-01
- **domain:** Code-based KEMs / Chinese NGCC standardization / decoding-failure cryptanalysis
- **working_title:** Does near-codeword leakage break TRIKE-2 within the NGCC 2^80 chosen-ciphertext budget?
- **contested_question:** For the actually submitted TRIKE-2, does failure-based static-key recovery need fewer than 2^80 decapsulations, or only about 2^5 observable failures with no demonstrated recovery at that budget?
- **current_belief_or_dispute:** Annechini, Barenghi and Pelosi, ePrint 2026/2935 (received 2026-11-18), prove near codewords give a DFR above the IND-CCA target and describe a key-recovery attack. Their abstract gives fewer than 2^80 random ciphertexts and a 2^65.52 static-key-recovery step at level 1. ngcc.dev's independent report kem-36-12 (2026-12-02) says those figures belong to a later revision with smaller blocks and no TRIKE-2. For submitted TRIKE-2 it measures DFR at least 2^-74.8 against a stated 2^-128, but estimates only about 2^5 failures in 2^80 queries and about 2^88 queries for the paper's roughly 2^13-failure attack. It classifies the submitted-parameter finding High, not Critical, and says recovery is not demonstrated there. The TRIKE team's 2026-12-04 PKC Forum reply acknowledges the DFR exceeds the bounds assumed in its IND-CCA analysis and promises a revised decoder, DFR analysis and parameter design. Thus the DFR breach is acknowledged; the submitted-set key-recovery exponent and the sufficiency of the proposed decoder revision remain open.
- **named_deciding_body:** Institute of Commercial Cryptography Standards (ICCS), NGCC public-key evaluation; TRIKE submission team for any decoder/parameter revision.
- **decision:** Advance, eliminate or accept a revised TRIKE after round one; the team decides whether decoder changes are submitted for the June checkpoint.
- **decision_date:** First-round evaluation expected completed by June 2027. No exact day.
- **date_confidence:** Official target, not a guaranteed ruling date. Inside 12 months on the published plan.
- **decision_clock_primary_source:** {title: "NGCC: First-Round Candidate Public-Key Cryptographic Algorithms", url: "https://www.niccs.org.cn/niccs/Notice/pc/content/content_2100875480644800512.html", publication_date: "2026-09-20", relevant_evidence: "ICCS announces 84 first-round public-key candidates and states the first-round evaluation is expected to be completed by June 2027."}
- **primary_sources_read:**
  - {citation: "Annechini, Barenghi, Pelosi, A Key Recovery Attack on TRIKE Based on Decoding Failures", url: "https://eprint.iacr.org/2026/2935", date: "received 2026-11-18", what_it_establishes: "Near-codeword DFR lower bound above requirement; claimed attack under 2^80 queries and 2^65.52 bit operations at level 1; toy validation at 2^29.50 queries."}
  - {citation: "ngcc.dev, TRIKE finding kem-36-12", url: "https://ngcc.dev/reports/kem-36.html", date: "finding 2026-12-02; fetched 2026-12-20", what_it_establishes: "Submitted-set measurements: TRIKE-2 DFR >=2^-74.8; about 2^5 failures at 2^80 queries; paper headline is a later revision; submitted recovery query count not computed and estimate about 2^88; reproduction scripts."}
  - {citation: "TRIKE team, Re: Round1: Public Comment: TRIKE", url: "https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/YRGLDAH5T32L6W72MXYD5N46QEBBBJ2E/", date: "2026-12-04", what_it_establishes: "Team acknowledges near codewords raise DFR above bounds assumed by current IND-CCA analysis; plans decoder optimization and revised DFR/parameter analysis."}
  - {citation: "ICCS, Evaluation Criteria for Public-Key Cryptographic Algorithms", url: "https://www.niccs.org.cn/niccs/Notice/tT7TSQiz.pdf", date: "October 2025", what_it_establishes: "Evaluation assumes attacker access to decapsulations of no more than 2^80 chosen ciphertexts; IND-CCA2 and security redundancy are criteria."}
- **closest_existing_work:** ePrint 2026/2935; ngcc.dev kem-36-12 and its harness; TRIKE team's response. No independent submitted-parameter recovery-query estimate or post-revision near-codeword DFR was found.
- **priority_and_novelty_assessment:** Highest. Fresh disclosure and response, explicit external deadline, reproducible code. Novel contribution is adjudicating the submitted TRIKE-2 attack exponent and testing whether the planned decoder change actually removes the dominant overlap classes, not repeating the acknowledged DFR failure.
- **proposed_new_result:** Reproduce the submitted decoder measurements and tighten confidence intervals. Instrument toy failures to measure the key-recovery signal per observed failure, then derive the query exponent for TRIKE-2 under explicit extrapolations. Separately test the team's revised decoder on near-codeword overlap classes 15-17 and report whether its DFR returns below 2^-128. Deliver either a sub-2^80 recovery argument or a reproducible statement that the NGCC budget exposes failures but not the advertised key recovery.
- **decision_changed:** A verified sub-2^80 recovery for submitted TRIKE-2 upgrades the finding from High to disqualifying. A verified repaired DFR changes the June recommendation for the revision. A negative recovery result corrects the headline while leaving the IND-CCA requirement breach intact.
- **data_and_inputs:** ePrint 2026/2935; TRIKE-2/-5/-7/-9 specs and reference/optimized code; ngcc-harness reproduction scripts; team revision if posted; measured overlap and failure tables.
- **cpu_feasibility:** Strong for reproduction: ngcc.dev reports about 30 seconds on 14 cores for TRIKE-2 checks and about two minutes for all four sets. Statistical toy recovery campaigns and confidence intervals fit the budget. Real-parameter recovery does not.
- **estimated_cpu_hours:** 20-50.
- **main_risks:** Exact submitted recovery cost may be unanswerable by experiment; toy extrapolation is model-dependent; team revision may land before analysis; NGCC proceedings are less transparent than NIST's; key-recovery novelty belongs to the paper authors and ngcc.dev already published the submitted-set DFR numbers.
- **falsification_tests:** (1) Reproduce a >2^80 lower bound for submitted TRIKE-2 recovery, killing the claimed under-budget full attack. (2) Find a revised decoder whose measured near-codeword DFR is below target, killing the current-parameter criticism. (3) Show the paper's 2^66.7/2^66.9 figures already apply to an official submitted revision, invalidating the mismatch premise.
- **plausible_citing_communities:** code-based cryptography and QC-MDPC researchers; NIST/NGCC PQC evaluators; cryptographic hardware and constant-time implementers; IND-CCA/FO security analysts.
- **gate_status_guesses:** clock pass/strong (official June 2027 target); contested pass but narrower than headline; CPU pass; novelty medium; citations pass.
- **kill_or_shelve_reason:** Do not kill. Downgrade if the sole claim becomes the acknowledged DFR breach, or if the team publishes a verified decoder with measured DFR below 2^-128 before independent work starts.
- **next_action:** Pull the harness and reproduction outputs, map exact code revision to submitted TRIKE-2, and build the failure-information model before investing in toy recovery experiments.

---

## S7-02

- **candidate_id:** S7-02
- **domain:** Ethereum consensus / post-quantum migration / BFT economic security
- **working_title:** Would PQ Orbit's 6,144-seat core actually preserve Ethereum's slashable economic finality?
- **contested_question:** At real validator consolidation, does the top-6,144 core hold enough stake that at least one third is slashable on conflicting finality, or does raising the per-seat cap to 8,192 ETH leave finality security materially below today's roughly 4.2 million ETH?
- **current_belief_or_dispute:** EIP-8558, created 2026-12-11, replaces proof aggregation with direct XMSS signatures from at most CORE_SIZE 6,144 plus rotating ORBIT_SIZE 2,048 attesters. Only the core counts for justification and finality. Parameters are explicitly provisional. The EIP says with the current 2,048 ETH maximum each seat gives about 12.6 million ETH core stake and about 4.2 million ETH slashable, but raising MAX_EFFECTIVE_BALANCE_PQ to 8,192 ETH could theoretically put about 50 million ETH in the core. It states economic security depends on how much stake consolidates and "should be measured before the fork is scheduled." This is an open quantitative dependence, not a published disagreement between two camps.
- **named_deciding_body:** All Core Devs Consensus (ACDC), with EIP authors and Ethereum Foundation PQ consensus researchers.
- **decision:** Select PQ Gasper or PQ Orbit for Izar and freeze Orbit's core/orbit sizes, balance cap and churn parameters if Orbit is chosen.
- **decision_date:** ACDC #194 is listed for 2026-12-22; pq.ethereum.org targets Izar in Q1/Q2 2027 and says PQ Gasper or PQ Orbit is TBD. No binding fork date or scheduled architecture vote verified.
- **date_confidence:** Target plus imminent working call; architecture decision plausibly inside H1 2027, not committed to a specific ballot date.
- **decision_clock_primary_source:** {title: "Post-Quantum Ethereum: public calls", url: "https://pq.ethereum.org/", publication_date: "page fetched 2026-12-20", relevant_evidence: "Lists ACDC #194 on 22 Dec 2026 and timeline 'Q1/Q2 2027 Izar: PQ Gasper or PQ Orbit, TBD'."}
- **primary_sources_read:**
  - {citation: "EIP-8558, Post-Quantum Orbit Consensus", url: "https://eips.ethereum.org/EIPS/eip-8558", date: "created 2026-12-11; fetched 2026-12-20", what_it_establishes: "Draft spec; provisional CORE_SIZE 6,144, ORBIT_SIZE 2,048, MAX_EFFECTIVE_BALANCE_PQ 8,192 ETH; Stake Behind Finality and Stake Concentration sections explicitly make security depend on measured consolidation."}
  - {citation: "Ethereum Foundation, Road to PQAI Security", url: "https://blog.ethereum.org/2026/12/08/pqai-2", date: "2026-12-08", what_it_establishes: "EF favours targeting Hegotá on mainnet in Q1 2027 for execution-layer PQAI; establishes institutional clock, not the later consensus architecture choice."}
- **closest_existing_work:** EIP-8558's own illustrative 12.6M/4.2M and 50M figures; EF PQ roadmap; validator consolidation analyses. No independent fork-state calculation of actual top-6,144 stake under the provisional caps was found.
- **priority_and_novelty_assessment:** Very high impact and clock. Novelty is an independent, reproducible measurement tied to a live provisional parameter table. It is lower on genuine contestability than TRIKE or BBR because the EIP authors already identify the dependence.
- **proposed_new_result:** Using a pinned beacon-chain state, compute active effective balances, apply the 8,192 ETH cap, select the top 6,144 by the EIP's ordering, and report total core stake, share of all stake, minimum slashable third, and sensitivity to consolidation scenarios. Add entry/exit churn simulation and concentration indices for operators and client diversity where public attribution permits. Report the break-even consolidation needed to match today's slashable ETH.
- **decision_changed:** A low measured core share weakens economic-finality claims and supports larger CORE_SIZE, a different cap/rotation rule or PQ Gasper. A high measured share strengthens Orbit and quantifies the security tradeoff ACDC must accept.
- **data_and_inputs:** Consensus-layer beacon states; EIP-8558 parameter and ordering rules; consolidation/churn equations; optional labelled operator data.
- **cpu_feasibility:** Strong. State processing and scenario simulation are CPU-only and small by cryptographic standards; downloading/pruning the state is the main engineering cost.
- **estimated_cpu_hours:** 10-30.
- **main_risks:** Validator set changes before decision; effective-balance cap may not equal consolidation; top-core ordering and tie-breaking details may change; ACDC may choose PQ Gasper, making Orbit analysis moot; measurement alone does not establish a vulnerability.
- **falsification_tests:** (1) A later EIP revision fixes a materially different architecture or the decision selects PQ Gasper. (2) Actual core stake comfortably exceeds one third of total and slashable stake exceeds today's level under conservative attribution. (3) The EIP already contains a current independent measurement using the same pinned state.
- **plausible_citing_communities:** Ethereum consensus researchers and client developers; staking operators/economists; PQ signature and BFT finality researchers; validator risk analysts.
- **gate_status_guesses:** clock pass/target; contested uncertain/open-quantitative; CPU pass; novelty medium; citations pass.
- **kill_or_shelve_reason:** Shelve if ACDC selects PQ Gasper or the final EIP already includes a reproducible current-state measurement. Do not present an open parameter dependence as a discovered flaw.
- **next_action:** Pin the EIP commit and a recent finalized beacon state, implement the cap-and-rank calculation, then check the next EIP revision before publishing.

---

## S7-03

- **candidate_id:** S7-03
- **domain:** Congestion control / IETF transport / BBRv3 coexistence
- **working_title:** How much relative harm does BBRv3 do to Reno/CUBIC, and in which network regimes?
- **contested_question:** Is BBRv3's documented coexistence limitation confined to large-BDP paths and a bounded throughput deficit for loss-based flows, or does it cause relative harm outside those regimes sufficient to bar or qualify IETF advancement?
- **current_belief_or_dispute:** draft-ietf-ccwg-bbr-07 is the current WG document (2026-11-18, expires 2027-05-06). IETF 127 CCWG minutes record Neal Cardwell saying BBRv2/v3 make bounded coexistence efforts with Reno/CUBIC but major changes for coexistence at large BDPs are out of scope. Martin Duke referenced earlier harm-measurement research; an audience member said fairness and throughput were well thought through but other factors such as bufferbloat were not and more metrics mattered. Chairs said move toward WG Last Call. Search-index evidence also points to slides reporting friendly behaviour only for smaller datacenter BDPs and to discussion of how much relative harm is acceptable. The exact quantitative boundary remains unresolved.
- **named_deciding_body:** IETF Congestion Control Working Group (CCWG) chairs and participants, then IESG for publication.
- **decision:** Whether to issue WG Last Call and advance BBRv3, possibly as Experimental with an explicit coexistence caveat.
- **decision_date:** No WGLC date verified. Minutes say move toward WGLC; draft expires 2027-05-06. Expiry is not a decision deadline.
- **date_confidence:** Likely inside 12 months but not dated. Do not count as a hard clock.
- **decision_clock_primary_source:** {title: "IETF 127 CCWG minutes", url: "https://datatracker.ietf.org/meeting/127/materials/minutes-127-ccwg-00", publication_date: "IETF 127, 2026; fetched 2026-12-20", relevant_evidence: "BBRv3 status: major changes for coexistence at large BDPs out of scope; calls for more metrics; Chairs: Move towards WG Last Call."}
- **primary_sources_read:**
  - {citation: "draft-ietf-ccwg-bbr-07", url: "https://datatracker.ietf.org/doc/draft-ietf-ccwg-bbr/07/", date: "2026-11-18", what_it_establishes: "Current WG draft; expires 2027-05-06; I-D Exists, not yet WGLC."}
  - {citation: "Datatracker document API", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-ietf-ccwg-bbr/", date: "fetched 2026-12-20", what_it_establishes: "Rev 07, update time, expiry, and draft-ietf state."}
- **closest_existing_work:** BBRv3 design papers, Google/Meta/Linux implementation reports, cited coexistence research, CCWG slide data and minutes. Independent topology sweep and replication of the boundary would add evidence, not a new algorithm.
- **priority_and_novelty_assessment:** High contestability and strong CPU testability, but lower clock confidence and standards leverage. A result can sharpen an Experimental-track caveat or support or oppose last call; it is unlikely to stop BBRv3 outright.
- **proposed_new_result:** Build an ns-3 or Linux-netem campaign crossing BBRv3 with Reno, CUBIC and a documented AQM over RTT, BDP, loss, queue size and flow count. Report Jain fairness, loss-based-flow throughput share, harm relative to a Reno/CUBIC baseline, bufferbloat and sensitivity to ACK aggregation. Delimit the parameter region where relative harm exceeds the RFC 9743 harm-assessment criteria or the draft stated deployment scope.
- **decision_changed:** A large, reproducible harm region outside the acknowledged large-BDP limitation forces stronger warnings, scope limits or algorithm changes before advancement. Confirming confinement supports a narrower Experimental claim.
- **data_and_inputs:** Linux BBRv3, Reno and CUBIC; ns-3 or netem/TC; AQM configurations; BBRv3 slides and prior harm studies; RFC 9743 harm criteria.
- **cpu_feasibility:** Strong for simulation. Hundreds of short emulated/simulated runs fit comfortably; no programmable hardware needed. Kernel/network namespace setup is more fragile than pure ns-3.
- **estimated_cpu_hours:** 40-60.
- **main_risks:** No dated decision; simulation cannot represent all Internet paths; AQM and pacing choices drive results; authors already concede large-BDP limitation; Experimental status tolerates disclosed limitations; real harm thresholds may be policy judgments.
- **falsification_tests:** (1) A final WGLC announcement or new revision changes the coexistence text. (2) The sweep finds harm only in the already acknowledged large-BDP regime. (3) Measured fairness is within the chosen harm criterion for all realistic combinations.
- **plausible_citing_communities:** IETF CCWG and transport researchers; Linux TCP/QUIC implementers; CDN and network operators; bufferbloat/AQM measurement community.
- **gate_status_guesses:** clock uncertain; contested pass; CPU pass; novelty medium; citations pass.
- **kill_or_shelve_reason:** Shelve if WGLC completes with the limitation explicitly scoped before experiments start, or if no defensible ex ante harm criterion can be chosen. Monitor CCWG mail for a dated last call.
- **next_action:** Pull slides and prior harm papers, fix the topology matrix and harm metric, and run a small BBRv3-versus-CUBIC calibration before full sweeps.

---

## S7-04

- **candidate_id:** S7-04
- **domain:** Multivariate signatures / NIST additional signatures Round 3 / MAYO structural forgery
- **working_title:** Does Ostuzzi's geometric forgery really put MAYO2 three bits below NIST Level I?
- **contested_question:** Under MAYO's own cost accounting, does the geometric-forgery plus multi-target attack reduce Round-3 MAYO2 below its required Level-I security by three bits, or does the claimed reduction rely on a more generous cost model than the submission uses?
- **current_belief_or_dispute:** ePrint 2026/2247 (received 2026-09-28, approved 2026-09-30) claims reductions of about 18 and 16 bits for Round-2 Level I/III, and about 6, 4 and 2 bits for Round-3 MAYO1/2/3, bringing MAYO2 below its requirement by 3 bits. The MAYO Round-3 spec changed MAYO2 from n=82 to n=86 after private notice of a new Schur-Macaulay-type attack and said the attack details were unavailable at submission. A cost-model rebuttal was reported only in a round-1 search snippet; no primary team rebuttal was recovered in round 2. The dispute is therefore real but the rebuttal side remains partly unverified.
- **named_deciding_body:** NIST PQC additional-signatures evaluators; MAYO team for a tweak or withdrawal.
- **decision:** Retain, enlarge or remove MAYO2; final candidate selection.
- **decision_date:** Round 3 announced 2026-05-14 and expected to last approximately two years, implying final selection around mid-2028. No interim tweak deadline verified.
- **date_confidence:** Final decision outside 12 months. The 7th PQC conference in spring/summer 2027 is a checkpoint, not the decision.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round of the Additional Digital Signatures for the PQC Standardization Process", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "Third phase expected to last approximately two years; seventh NIST PQC conference planned late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Massimo Ostuzzi, Geometric Forgeries: Structural Cryptanalysis of MAYO", url: "https://eprint.iacr.org/2026/2247", date: "received 2026-09-28; approved 2026-09-30", what_it_establishes: "Exact claimed Round-3 reductions 6/4/2 bits and MAYO2 below its requirement by 3 bits; geometric polar-cancellation forgery and homogeneous multi-target reduction."}
  - {citation: "MAYO Round-3 specification", url: "https://pqmayo.org/assets/specs/mayo-round3.pdf", date: "PDF created 2026-09-01 per round 1", what_it_establishes: "MAYO2 Round-3 parameters and changelog acknowledging a late-disclosed Schur-Macaulay-type attack whose details were unavailable at submission."}
  - {citation: "NIST Round-3 Additional Signatures project page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "Official candidate list and public-comment process; MAYO remains listed; HAWK withdrawn."}
- **closest_existing_work:** Ostuzzi preprint; MAYO spec/changelog; Pseudo-Oil Attack (ASIACRYPT 2026); Li-Tao and Merz-Ran Schur-Macaulay work. Novelty is independent reproduction of the exact reduction and cost accounting, not restating bit numbers.
- **priority_and_novelty_assessment:** High scientific value, clock-gated. A verified 3-bit deficit directly threatens a named NIST Level-I parameter. Round 1 already surfaced it, so round 2 adds only stricter clock grading and a narrower decisive cost-audit plan.
- **proposed_new_result:** Reproduce each forgery and multi-target probability at toy MAYO parameters; extract operation counts, memory and parallelism for the real reduction; compare MAYO's accounting with the paper. Report whether the three-bit deficit survives, shrinks, or disappears.
- **decision_changed:** Confirming a deficit supports a MAYO2 tweak or withdrawal. Refuting it restores the submission estimate. Either is useful only if delivered before the team freezes another revision, which is not a dated event.
- **data_and_inputs:** ePrint 2026/2247 and artifacts if released; official spec/reference code; Pseudo-Oil reduction; bit-cost conventions.
- **cpu_feasibility:** Good for toy forgeries and symbolic operation accounting. Real MAYO2 is infeasible. Memory control matters at larger toy instances.
- **estimated_cpu_hours:** 40-60 for the narrowed independent audit; a full reimplementation with large toys could exceed 100.
- **main_risks:** Artifact incompleteness; cost-model disagreement is partly conventional; not an end-to-end real-key experiment; final NIST decision outside 12 months; round-1 work already disclosed the headline.
- **falsification_tests:** (1) A flaw in the descent, pseudo-oil composition or rescaling probability at toy size. (2) Dominant work is inherently sequential and raises total cost above 2^128 under NIST accounting. (3) A newer official MAYO revision already repairs the parameter or the team publishes a verified cost rebuttal.
- **plausible_citing_communities:** NIST PQC evaluators; multivariate/UOV cryptanalysts; PQ security-estimation researchers; embedded signature implementers.
- **gate_status_guesses:** clock fail; contested pass; CPU pass/medium; novelty medium because already public; citations pass.
- **kill_or_shelve_reason:** Fails strict clock as a decision opportunity. Keep as high-value second-wave research only if a primary source announces a MAYO tweak or NIST interim ruling before the 2027 conference.
- **next_action:** Search for a primary MAYO-team response and revised spec; only then decide whether a narrow cost audit is still novel.

---

## S7-05

- **candidate_id:** S7-05
- **domain:** Isogeny-based signatures / SQIsign / concrete security estimation
- **working_title:** Do December 2026 root-finding and ordering speedups push the p^(1/3) EndRing attack below SQIsign v3.0 Level-I security?
- **contested_question:** When root-finding, decreasing-prime ordering, memory and claw-finding probability are all charged at SQIsign v3.0 Level I, does the concrete attack cost fall below the claimed classical security target?
- **current_belief_or_dispute:** Wesolowski, ePrint 2026/1486 (approved 2026-07-23), gives time and memory p^(1/3+o(1)) under a smoothness heuristic and explicitly says concrete impact is unclear because of superpolynomial overhead hidden in o(1) and huge memory. Mamah and Jao, ePrint 2026/3138 (received 2026-12-01), accelerate the dominant root-finding. Their exact cost model makes decreasing-order list construction 16, 40 and 26 times cheaper for original NIST-I, NIST-III and updated v3.0 NIST-I primes. They estimate 3.6 to 5.7 bits off list construction at v3.0 Level I, up to 9.4 if arithmetic gains carry, but explicitly say a comprehensive assessment still needs memory, valid-claw probability and optimal smoothness bound. No below-target verdict is claimed. No SQIsign-team parameter response was recovered.
- **named_deciding_body:** NIST additional-signatures Round-3 evaluation and SQIsign team.
- **decision:** Whether SQIsign v3.0 Level-I parameters retain adequate margin or require enlargement.
- **decision_date:** Same approximately-two-year NIST Round-3 clock, final around 2028; no parameter-response deadline found.
- **date_confidence:** Final decision outside 12 months. No dated interim action verified.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "Approximately two-year evaluation; 7th conference planned late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Wesolowski, The supersingular isogeny problem in time and memory p^(1/3+o(1))", url: "https://eprint.iacr.org/2026/1486", date: "received 2026-07-20; approved 2026-07-23", what_it_establishes: "Asymptotic algorithm under plausible heuristic; concrete parameter impact explicitly unresolved."}
  - {citation: "Mamah and Jao, Concretely Accelerating the Claw-Search Attack on the Endomorphism Ring Problem", url: "https://eprint.iacr.org/2026/3138", date: "received 2026-12-01", what_it_establishes: "Norm-one torus root finder; 16/40/26 times cheaper list construction; measured C speedups on 48-57 bit primes; 3.6-5.7 bit reduction at SQIsign v3.0 Level I, up to 9.4; comprehensive assessment still open."}
  - {citation: "NIST Round-3 project page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "SQIsign remains an official Round-3 candidate."}
- **closest_existing_work:** Wesolowski; Mamah earlier cost model; the new Mamah-Jao C implementation; MIKE estimates cited in the abstract. Novel result would be independent reproduction and an explicit time-memory-claw accounting.
- **priority_and_novelty_assessment:** Fresh concrete follow-up to a major asymptotic result. Scientific value high but clock fails and the paper already supplies measured speedups. Only an explicit target-crossing verdict would be decision-relevant.
- **proposed_new_result:** Reproduce the C/FLINT comparisons on available 48-57 bit primes, fit the extrapolation, and compute exact costs for SQIsign v3.0 Level I under stated RAM and arithmetic models, including memory-access cost, claw probability and optimal B. Report whether any realistic model crosses the target.
- **decision_changed:** A verified below-target concrete estimate triggers a SQIsign parameter response. A verified margin closes the question. Without either, NIST's 2028 clock is unaffected.
- **data_and_inputs:** ePrint 2026/3138 C code and cost model; Sage/FLINT baselines; SQIsign v3.0 primes; memory and smoothness models.
- **cpu_feasibility:** Good on the paper's small primes; 16 GB may constrain larger validation and claw search. Extrapolation and arithmetic modeling dominate.
- **estimated_cpu_hours:** 30-60.
- **main_risks:** Clock outside window; no claimed below-target result; code availability; memory models can dominate; authors already disclose the main speedups; asymptotic-to-concrete gap may remain irreducible.
- **falsification_tests:** (1) C implementation does not reproduce measured speedups. (2) Under NIST-style RAM accounting no Level-I cost crosses target. (3) A newer SQIsign revision already raises parameters or the team publishes a response.
- **plausible_citing_communities:** isogeny-based cryptography researchers; NIST PQC evaluators; concrete security-estimation and cryptanalytic-algorithm engineers; PQ signature implementers.
- **gate_status_guesses:** clock fail; contested open but no concrete deficit; CPU pass/medium; novelty medium; citations pass.
- **kill_or_shelve_reason:** Shelve as second-wave unless a primary source reports a Level-I deficit or an SQIsign tweak cites 2026/3138. The December paper improves disclosure but does not itself create a 12-month decision.
- **next_action:** Check artifact availability and SQIsign team mail; extract exact target bit-strength convention before coding.

---

## S7-06

- **candidate_id:** S7-06
- **domain:** Multivariate cryptanalysis / divided-power wedge attacks / UOV-family parameters
- **working_title:** Are Li-Tao conditional divided-power reductions real for submitted UOV, MAYO and SNOVA sets?
- **contested_question:** Do the conjectural Hilbert-series estimates in ePrint 2026/2272 survive exact small-parameter verification and reduce any named submitted parameter below its claimed security level?
- **current_belief_or_dispute:** Li and Tao (received 2026-09-30) introduce divided-power wedge attacks over arbitrary characteristic, recover the hidden oil space when v>=2m and estimate cost using conjectural Hilbert-series predictions. They claim conditional reductions versus their own baselines: 2 bits for three UOV sets, 3-14 bits for selected additional MAYO sets, 2-24 bits for three selected additional SNOVA sets, and no improvement for studied QR-UOV sets. The paper itself labels estimates conditional. No primary submission-team rebuttal was recovered. Whether any main NIST parameter is affected is not established by the abstract.
- **named_deciding_body:** NIST additional-signatures evaluators and affected UOV/MAYO/SNOVA teams.
- **decision:** Whether any named set requires repair or withdrawal, and whether the estimates become accepted attack baselines.
- **decision_date:** NIST Round-3 final evaluation around 2028; no interim deadline verified.
- **date_confidence:** Outside 12 months.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "Approximately two-year third phase; 7th conference late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Li and Tao, Attacking UOV-based Signatures over divided power algebras", url: "https://eprint.iacr.org/2026/2272", date: "received 2026-09-30", what_it_establishes: "Divided-power construction, oil-space recovery criterion, conjectural Hilbert-series predictions, conditional reductions and explicit selected-additional scope."}
  - {citation: "NIST Round-3 page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "UOV, MAYO, SNOVA and QR-UOV remain official Round-3 candidates."}
- **closest_existing_work:** Merz-Ran exterior-algebra/Schur-Macaulay line; Ding-Li-Tao ideal inclusion; this paper arbitrary-characteristic extension. Novelty would be machine verification of the rank predictions and mapping estimates to actual submission rows.
- **priority_and_novelty_assessment:** Strong technical cryptanalysis but duplicates a line already public in round 1 and lacks a dated near-term decision. The useful result is distinguishing genuine main-parameter impact from conditional gains on optional rows.
- **proposed_new_result:** Generate exact small UOV/SNOVA instances where Hilbert series and solving degrees can be computed, compare predictions with Gröbner/linear-algebra outcomes across attack levels, and map any verified gain to the official Round-3 parameter tables. Deliver a table of proved, empirically supported and still conjectural rows.
- **decision_changed:** A main submitted set falling below target forces a parameter response. A proof or counterexample to the Hilbert prediction changes the attack status across the UOV family.
- **data_and_inputs:** ePrint 2026/2272 and artifacts if any; official parameter tables; small-field Gröbner-basis tools and multigraded Hilbert-series code.
- **cpu_feasibility:** Moderate on toy and medium parameters; exact Gröbner computations can explode. Real-parameter key recovery is infeasible.
- **estimated_cpu_hours:** 30-50 for scaled verification only.
- **main_risks:** Conjecture may not be provable or falsifiable in budget; complexity explosion; estimates only for selected additional sets; final decision outside window; overlap with 2026/2444 and prior Merz-Ran work.
- **falsification_tests:** (1) Find a small instance whose actual solving degree or rank differs from the predicted series. (2) Show all reductions apply only to optional rows no submitter uses. (3) Find an official revision already removing those rows.
- **plausible_citing_communities:** multivariate/UOV cryptanalysts; NIST PQC evaluators; commutative-algebra and Gröbner-basis researchers; SNOVA/MAYO implementers.
- **gate_status_guesses:** clock fail; contested conditional; CPU medium; novelty medium/low; citations pass.
- **kill_or_shelve_reason:** Not a 12-month decision candidate. Shelve unless a team response or NIST interim action makes a named set operative before the conference.
- **next_action:** Obtain full paper and parameter tables; first test whether exact Hilbert-series verification is computationally accessible at meaningful sizes.

---

## S7-07

- **candidate_id:** S7-07
- **domain:** Multivariate signatures / multigraded Schur-Macaulay attacks / NIST Round 3
- **working_title:** Does the up-to-61-bit Li-Tao reduction hit any main MAYO or QR-UOV submission row?
- **contested_question:** Are the claimed up-to-61-bit cost reductions and Level-III/V failures for alternating parameters real, and do they touch a main submitted parameter set rather than optional rows?
- **current_belief_or_dispute:** Li and Tao, ePrint 2026/2444 (received 2026-10-11), extend Schur-Macaulay via multigraded p-truncated polynomial algebras, divided powers and transfer relation spaces. They claim reductions up to 61 bits for selected additional MAYO sets, improvement over the classical wedge attack for selected QR-UOV parameters, and that certain alternating MAYO parameters fail NIST Levels III and V. The abstract explicitly says Hilbert-series conjectures and structured rank predictions underpin complexity estimates. It does not claim the primary MAYO/QR-UOV rows fail. No primary team response recovered.
- **named_deciding_body:** NIST additional-signatures evaluators and MAYO/QR-UOV teams.
- **decision:** Whether affected parameter rows must be removed, resized or reclassified; final candidate selection.
- **decision_date:** Approximately 2028, outside 12 months; 2027 conference is only a checkpoint.
- **date_confidence:** Final outside; no interim date verified.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "Third phase approximately two years; seventh conference late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Li and Tao, Extending the Schur--Macaulay Framework for UOV Attacks via Truncated Polynomial Algebras", url: "https://eprint.iacr.org/2026/2444", date: "received 2026-10-11", what_it_establishes: "Conjectural Hilbert-series and structured-rank basis; reductions up to 61 bits on selected additional MAYO sets; certain alternating parameters fail Levels III/V."}
  - {citation: "NIST Round-3 page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "Official MAYO and QR-UOV candidate status."}
- **closest_existing_work:** ePrint 2026/2272 by same authors; Merz-Ran; round-1 C1-06. Increment over round 1 is the primary abstract explicit conjecture and alternating scope, which sharpens why headline bit reductions may not bind submitted rows.
- **priority_and_novelty_assessment:** High technical interest, weak clock. Independent verification of the algebraic predictions and row mapping is publishable only if it resolves a main parameter, not merely an optional row.
- **proposed_new_result:** Compute multigraded Hilbert series and quotient dimensions exactly on small structured instances; compare predicted versus observed solving degrees; map affected rows to the official tables and identify whether any mandated parameter is below target.
- **decision_changed:** A verified main-row failure forces a tweak. A proof of the series or a counterexample validates or retires the estimates. Confirming only optional-row impact changes little.
- **data_and_inputs:** Full ePrint 2026/2444; official MAYO/QR-UOV specs; structured linear algebra and Gröbner software.
- **cpu_feasibility:** Moderate for small/medium structured ranks; exact symbolic Hilbert series and real parameters can exceed 16 GB. 30-50 CPU-hours for scaled experiments only.
- **estimated_cpu_hours:** 30-50.
- **main_risks:** Conjectural foundation; optional rows; overlap with S7-06; artifact availability; final decision outside window.
- **falsification_tests:** (1) Exact small-instance series disagrees with the prediction. (2) No named main row fails. (3) Authors supply a proof or official spec already removes alternating rows.
- **plausible_citing_communities:** multivariate/UOV cryptanalysts; NIST PQC evaluators; algebraic cryptanalysis and Gröbner-basis researchers; MAYO/QR-UOV implementers.
- **gate_status_guesses:** clock fail; contested conditional; CPU medium; novelty medium; citations pass.
- **kill_or_shelve_reason:** Shelve as second-wave. Revive on primary evidence that a main parameter is affected or that a team changes a named row.
- **next_action:** Read full paper and map selected and alternating rows to exact official parameter names before any computation.

---

## S7-08

- **candidate_id:** S7-08
- **domain:** WebPKI / Chrome root program / P-256 CA sunset
- **working_title:** How many publicly trusted certificates still chain to a P-256 CA key on the 2027-03-15 cutoff?
- **contested_question:** Is Chrome's count that more than 99% of affected certificates expire before the cutoff sufficient, given independent CT counts of millions of remaining long-lived certificates concentrated in a few CA owners?
- **current_belief_or_dispute:** A Chrome Root Program message of 2026-12-03 says that from 00:00:00 UTC on 2027-03-15 Chrome plans to block TLS server-authentication certificates that chain to a Chrome Root Store root if any CA certificate in the chain, root, subordinate or cross-certificate, has an ECDSA P-256 key. It applies regardless of issuance or expiry; subscriber leaf keys are unaffected. As of 2026-12-02 Chrome counts about 330 trusted subordinate CA certificates and 3 roots with P-256 keys, operated by 8 CA owners, accounting for about 25% of unexpired trusted TLS certificates. Chrome says more than 99% of those were due to expire before the cutoff. It ordered CAs to stop issuing from P-256 CAs now, make compliant chains the default for automated issuance, notify subscribers, and send weekly progress updates. Independent ctlogs.dev analysis cited in search-index results reports about 3.36 million currently valid certificates covering 240,307 hostnames, with 98.5% chaining to one root, Amazon Root CA 4. Both kinds of count can be true: 99% expiry still leaves millions when the base is huge. The open dispute is whether that residual is operationally negligible or concentrated enough to cause avoidable breakage. Chrome explicitly says it may move the date earlier or restrict more algorithms, so this is a one-way risk, not a promised extension.
- **named_deciding_body:** Chrome Root Program, with CA/Browser Forum and root operators implementing renewal.
- **decision:** Block P-256 CA chains in Chrome 164 and later on the stated date, or move enforcement earlier and add restrictions; CAs must migrate issuance and replace surviving certificates.
- **decision_date:** 2027-03-15 00:00:00 UTC as announced 2026-12-03; Chrome warns the date could move earlier. Inside 12 months.
- **date_confidence:** High for the stated cutoff; direction of any change is earlier, not later.
- **decision_clock_primary_source:** {title: "Chrome will soon block certificate chains that include P-256 CA keys", url: "https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o", publication_date: "2026-12-03", relevant_evidence: "Starting 00:00:00 UTC on March 15, 2027 Chrome plans to block TLS server-authentication certificates if any CA certificate in the chain has a P-256 key; about 25% of unexpired trusted certificates affected, >99% due to expire before cutoff; date may move earlier."}
- **primary_sources_read:**
  - {citation: "Chrome Root Program, Chrome will soon block certificate chains that include P-256 CA keys", url: "https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o", date: "2026-12-03", what_it_establishes: "Exact scope, cutoff, Chrome 164, 330 subordinate CAs plus 3 roots, 8 owners, 25% of unexpired certificates, >99% expiry, weekly CA reporting and possible earlier action."}
  - {citation: "Mail-archive mirror of the same CCADB message", url: "https://www.mail-archive.com/public@ccadb.org/msg00608.html", date: "2026-12-03", what_it_establishes: "Search-index full-text confirmation of the primary message; links Google post keeping-https-connections-safe-in-chrome."}
  - {citation: "ctlogs.dev, P-256 certificate sunset analysis", url: "https://ctlogs.dev/", date: "2026; search-index evidence only", what_it_establishes: "Independent CT-derived residual counts, hostname count and Amazon-root concentration; exact permalink and snapshot date unverified."}
- **closest_existing_work:** Chrome's own CCADB counts and CA weekly surveys; ctlogs.dev CT scan; CCADB CA ownership and revocation data. Independent time-series reconciliation and per-operator forecast would add evidence.
- **priority_and_novelty_assessment:** Hard dated clock and fresh 2026-12-03 announcement, with a clear quantitative residual tail. The direction is already decided, but the large residual and eight-owner concentration make readiness measurable. Research can identify hotspots or justify targeted outreach, not offer a new security mechanism. Novelty is measurement, not cryptanalysis.
- **proposed_new_result:** Reproduce residual counts from CT logs and CCADB root ownership; stratify by expiry date, CA owner, automation/ACME use and hostname concentration; estimate weekly replacement velocity needed to reach zero by the cutoff. Report whether the residual is broad or a small number of long-lived enterprise/device certificates requiring exceptions.
- **decision_changed:** Evidence of a large unconverted concentration could prompt targeted Chrome/CA intervention or earlier escalation. Evidence of rapid decay validates the cutoff. Chrome states any change would be earlier or broader, not a relaxation.
- **data_and_inputs:** CT log certificates, CCADB root/operator ownership, Chrome counts, CA weekly updates, renewal dates and ACME indicators.
- **cpu_feasibility:** Moderate. Parsing millions of certificates is CPU-only, but obtaining/retaining raw CT data may exceed 16 GB; filtered extracts or weekly snapshots are preferable.
- **estimated_cpu_hours:** 20-50, excluding large downloads and storage.
- **main_risks:** Decision already announced and one-way; exact ctlogs.dev permalink unverified; counts moving weekly; public CT does not cover private roots; certificate-to-domain inference can overcount; Chrome may act earlier; CA weekly updates may be non-public.
- **falsification_tests:** (1) Official CCADB updates or CA reports already show residual near zero or clearing fast enough by March. (2) Independent scan finds no multi-million tail or finds it distributed across many owners rather than concentrated. (3) Chrome confirms earlier enforcement regardless.
- **plausible_citing_communities:** WebPKI/CA/Browser Forum operators; certificate transparency monitors; enterprise TLS and device-lifecycle teams; applied PKI researchers.
- **gate_status_guesses:** clock pass/hard; contested open-risk but not factual; CPU medium; novelty low/medium; citations pass.
- **kill_or_shelve_reason:** Lower priority than a live standards choice because the rule is fixed and can only tighten. Keep only as monitoring/public-interest measurement, not a decisive cryptanalysis mission.
- **next_action:** Recover the exact ctlogs.dev permalink, snapshot the Dec 2 Chrome counts, and check whether official weekly CA progress data is public before scanning CT.

---

## S7-09

- **candidate_id:** S7-09
- **domain:** Post-quantum PKI / Merkle Tree Certificates / Chrome CQRS bootstrap
- **working_title:** Do Chrome Q1-2027 CT-operator MTC cosigners provide independent split-view detection?
- **contested_question:** Under Chrome's Phase-2 plan to bootstrap MTCs with existing CT log operators, how many genuinely independent cosigners can a relying-party policy require, and does accepting any one of three preserve transparency guarantees?
- **current_belief_or_dispute:** Google's 2026-02-27 post says Chrome has no immediate plan to add traditional X.509 PQ certificates, favors MTCs, and intends in Phase 2 (Q1 2027) to invite CT log operators with at least one usable log in Chrome before 2026-02-01 to bootstrap public MTCs. Early in Phase 2 it will finalize CQRS onboarding requirements; Phase 3 is Q3 2027. draft-ietf-plants-merkle-tree-certs-09 (2026-12-11) defines cosigners and says relying parties choose quorums. It warns that if a relying party accepts any one of three cosigners, monitors SHOULD check all three or a malicious CA may send split views; larger quorums cost more but reduce trust in one cosigner. Chrome has not published a final independence or quorum rule for Phase 2. The open question is whether its eligible operator pool has enough separate trust domains to make the intended transparency claim meaningful.
- **named_deciding_body:** Chrome Root Program / Chrome Quantum-resistant Root Program (CQRS), with IETF PLANTS and CT log operators.
- **decision:** Finalize Phase-2 operator eligibility, cosigner roles and quorum requirements; invite first public MTC operators.
- **decision_date:** Phase 2 Q1 2027; onboarding requirements to be finalized early in Phase 2. Phase 3 Q3 2027.
- **date_confidence:** Public target, inside 12 months; exact requirement publication date not fixed.
- **decision_clock_primary_source:** {title: "Cultivating a robust and efficient quantum-safe HTTPS", url: "https://security.googleblog.com/2026/02/cultivating-robust-and-efficient.html", publication_date: "2026-02-27", relevant_evidence: "Phase 2 Q1 2027 invites CT log operators with usable Chrome log before 2026-02-01; requirements finalized early Phase 2; Phase 3 Q3 2027."}
- **primary_sources_read:**
  - {citation: "Google Security Blog, Cultivating a robust and efficient quantum-safe HTTPS", url: "https://security.googleblog.com/2026/02/cultivating-robust-and-efficient.html", date: "2026-02-27", what_it_establishes: "MTC preference, CT-operator bootstrap criterion and phase dates."}
  - {citation: "draft-ietf-plants-merkle-tree-certs-09", url: "https://www.ietf.org/archive/id/draft-ietf-plants-merkle-tree-certs-09.txt", date: "2026-12-11", what_it_establishes: "Cosigner roles, relying-party quorum tradeoffs, any-one-of-three split-view monitor warning, availability and cost considerations."}
- **closest_existing_work:** PLANTS MTC draft; Chrome CT log policy and operator list; transparency-witness research. Novelty is a graph/independence audit of the actual bootstrap pool and quorum policies, not a new transparency design.
- **priority_and_novelty_assessment:** Good forward-looking clock and fresh draft. Policy is still open, so quantitative evidence could influence Phase-2 requirements. Impact is narrower than TRIKE or Orbit.
- **proposed_new_result:** Map eligible Chrome CT logs to legal operators, hosting/control dependencies and jurisdictions; compute how many independent operators remain under plausible ownership groupings; simulate split-view detection for any-one-of-three, two-of-three and mirroring-cosigner policies. Report minimum quorum that spans at least two independent trust domains and whether the Phase-2 pool supports it.
- **decision_changed:** If the eligible pool collapses to too few independent operators, Chrome must widen bootstrap eligibility, require independent mirrors or strengthen quorum/monitoring rules. A healthy pool supports the plan.
- **data_and_inputs:** Chrome CT log list and operator metadata, usable-before date, corporate ownership, MTC draft cosigner rules.
- **cpu_feasibility:** Strong. Graph analysis and quorum simulation are tiny; evidence collection is manual and time-sensitive.
- **estimated_cpu_hours:** 8-20.
- **main_risks:** Chrome may treat CT operator experience as sufficient and reject an independence metric; ownership data may lag; final rule may use operators plus other cosigner classes; blog says requirements still evolving; no guarantee research is read before Q1.
- **falsification_tests:** (1) Chrome publishes final Phase-2 rules requiring two independent cosigners or diverse mirrors, resolving the question. (2) Eligible logs map to ample independent operators, making concentration concern moot. (3) Draft revision changes cosigner model before work starts.
- **plausible_citing_communities:** WebPKI/CQRS and CA/Browser Forum; CT log operators and monitors; transparency-witness researchers; PQ PKI protocol designers.
- **gate_status_guesses:** clock pass/target; contested open-policy; CPU pass; novelty medium; citations pass.
- **kill_or_shelve_reason:** Monitor for final Phase-2 rules. Shelve if Chrome publishes a binding independent-quorum requirement before analysis begins.
- **next_action:** Snapshot eligible CT log/operator mappings and the exact MTC draft cosigner model; distinguish policy recommendation from cryptographic guarantee in any writeup.

---

## S7-10

- **candidate_id:** S7-10
- **domain:** Routing security / RPKI ASPA / IETF IESG evaluation
- **working_title:** Does ASPA validation algorithm contradict its preprocessing and mitigation rules for malformed AS_PATHs?
- **contested_question:** For AS_PATHs containing AS_SET or a mismatched leftmost ASN, how many reachable cases produce the incompatible outcomes alleged in the DISCUSS: treat-as-withdraw under Section 5.1 versus Invalid and mandatory retention under Sections 5.5-5.7?
- **current_belief_or_dispute:** draft-ietf-sidrops-aspa-verification-34 (2026-12-17) is in IESG Evaluation with two DISCUSSes and needs two more YES/NO OBJECTION positions. Jen Linkova's 2026-12-09 DISCUSS on -33 says Sections 5.5/5.6 repeat steps that belong before validation, and that Section 5.1 would withdraw routes with AS_SET/AS_CONFED_SET or mismatched neighbor AS while 5.5/5.6 label them Invalid and 5.7 says keep in Adj-RIB-In. Version -34 still contains those steps and retention language, but also says the checks are complementary and, if implemented, MUST precede ASPA; if not enforced, such routes are evaluated Invalid. Whether that conditional wording resolves the contradiction is the live dispute. Ketan Talaulikar's 2026-12-14 DISCUSS separately says peering relationship is a required per-session input not clearly specified. These are normative ambiguities, not empirical findings.
- **named_deciding_body:** SIDROPS WG and responsible AD Mohamed Boucadair, then IESG.
- **decision:** Resolve DISCUSSes and approve or return the ASPA verification document for publication.
- **decision_date:** No telechat date listed; IESG Evaluation as of 2026-12-20. Likely weeks/months, but no dated commitment.
- **date_confidence:** Likely inside 12 months, not fixed.
- **decision_clock_primary_source:** {title: "draft-ietf-sidrops-aspa-verification IESG evaluation record", url: "https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/ballot/", publication_date: "ballots 2026-12-09 and 2026-12-14; fetched 2026-12-20", relevant_evidence: "IESG Evaluation, AD Followup; two DISCUSSes; needs two more YES/NO OBJECTION positions to pass."}
- **primary_sources_read:**
  - {citation: "draft-ietf-sidrops-aspa-verification-34", url: "https://www.ietf.org/archive/id/draft-ietf-sidrops-aspa-verification-34.txt", date: "2026-12-17", what_it_establishes: "Sections 5.1, 5.5-5.7 text; conditional preprocessing, Invalid outcomes and Adj-RIB-In retention; expiry 2027-06-20."}
  - {citation: "IESG ballot record", url: "https://datatracker.ietf.org/doc/draft-ietf-sidrops-aspa-verification/ballot/", date: "fetched 2026-12-20", what_it_establishes: "DISCUSS positions and unresolved status."}
- **closest_existing_work:** ASPA profile and verification drafts, SIDROPS reviews, IESG ballot positions. Novel contribution could be a formal state-machine test enumerating outcome discrepancies, but not a new attack.
- **priority_and_novelty_assessment:** Live clock but low research novelty. The issue is a specification consistency bug likely resolved by wording. It does not match the contested quantitative prediction sought by the mission.
- **proposed_new_result:** Encode Sections 5.1, 5.5-5.7 as a small executable state machine; enumerate AS_PATH feature combinations and report where final FIB/Adj-RIB-In disposition differs. Propose a minimal normative precondition or outcome-table patch.
- **decision_changed:** A concrete discrepancy may force normative text changes before approval. If conditional preprocessing makes the procedures disjoint, the DISCUSS can be withdrawn. Either outcome is useful to the IETF but small.
- **data_and_inputs:** Draft text, RFC 9774/7606/4271 error handling, ASPA validation pseudocode.
- **cpu_feasibility:** Strong, minutes to a few CPU-hours. Main work is protocol interpretation.
- **estimated_cpu_hours:** 2-10.
- **main_risks:** Editorial issue may resolve before analysis; author intent clear from conditional wording; no quantitative empirical dispute; second DISCUSS about missing input may dominate; no dated telechat.
- **falsification_tests:** (1) New revision removes duplicate steps or explicitly scopes standalone behavior. (2) All malformed cases are excluded by required preprocessing, so no reachable contradiction exists. (3) Ballot positions clear before publication of analysis.
- **plausible_citing_communities:** SIDROPS/RPKI and BGP routing-security engineers; IETF IESG reviewers; router implementers; network-operations researchers.
- **gate_status_guesses:** clock pass/likely but undated; contested pass but normative not quantitative; CPU pass; novelty low; citations medium.
- **kill_or_shelve_reason:** Low mission fit. Do not prioritize unless the goal is a rapid IETF specification-quality paper; monitor -35 and ballot status.
- **next_action:** Recheck ballot after the next revision; only pursue if the contradiction survives explicit conditional wording and an implementer reports divergent behavior.

---

## S7-11

- **candidate_id:** S7-11
- **domain:** CFRG / hybrid PQ/T KEMs / machine-checked proofs
- **working_title:** Can seeded CG/CK hybrid KEMs claim standard-model LEAK-BIND after the CFRG last-call finding?
- **contested_question:** Does a valid standard-model reduction exist for seeded CG/CK binding when LEAK-BIND exposes the decapsulation seed, or must the guarantee be restricted to expanded keys or the ROM?
- **current_belief_or_dispute:** CFRG chairs' 2026-07-24 RGLC conclusion says draft-irtf-cfrg-hybrid-kems-12 cannot go to IRSG unchanged. Mandatory corrections include the seeded CG/CK LEAK-BIND argument: the PRG bridge is invalid when the adversary receives the seed, which lets it recompute PRG output. The draft must restrict the claim or supply another argument. Stebila-Steckel's 2026-07-22 machine-checked analysis found no attack but could prove seeded variants only in the ROM. Chairs also required concrete fixes for all-zero X25519 output, explicit rejection, key distributions and negative tests. Draft remains rev -12 (2026-07-24), Waiting for Document Shepherd, as of 2026-12-20. This is an acknowledged proof gap, not a live dispute that an attack exists.
- **named_deciding_body:** CFRG chairs with focused evaluation, then IRTF Chair.
- **decision:** Accept revised claims, proofs, code and vectors and advance to IRTF Chair; no second full RGLC currently planned.
- **decision_date:** Focused evaluation active; draft expires 2027-01-07. No exact ruling date verified; likely before IETF 128 or shortly after.
- **date_confidence:** Short active clock, estimated.
- **decision_clock_primary_source:** {title: "Conclusion of RG Last Call on draft-irtf-cfrg-hybrid-kems and draft-irtf-cfrg-concrete-hybrid-kems", url: "https://mailarchive.ietf.org/arch/msg/cfrg/v9fEHQj3QTUpdu72AzjyyrY4j2g/", publication_date: "2026-07-24", relevant_evidence: "Mandatory corrections, including seeded CG/CK LEAK-BIND, and focused-evaluation path."}
- **primary_sources_read:**
  - {citation: "CFRG chairs RGLC conclusion", url: "https://mailarchive.ietf.org/arch/msg/cfrg/v9fEHQj3QTUpdu72AzjyyrY4j2g/", date: "2026-07-24", what_it_establishes: "Binding correction list and focused evaluation."}
  - {citation: "Stebila and Steckel, machine-checked analysis report", url: "https://raw.githubusercontent.com/ProofFrog/examples/main/applications/cfrg-hybrid-kems/REPORT-CFRG-20260722.md", date: "2026-07-22", what_it_establishes: "57 ProofFrog proofs; no attack; seeded LEAK-BIND only in ROM; other concrete-model findings."}
  - {citation: "Datatracker API, draft-irtf-cfrg-hybrid-kems", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-hybrid-kems/", date: "fetched 2026-12-20", what_it_establishes: "Still rev -12 dated 2026-07-24, Waiting for Document Shepherd, expiry 2027-01-07."}
- **closest_existing_work:** Draft proofs; Stebila-Steckel ProofFrog/EasyCrypt models; chairs determination. Independent proof checking and repaired concrete test vectors remain useful but incremental.
- **priority_and_novelty_assessment:** Active clock and publication consequence, but the key gap is already public and ordered fixed. A new reduction or separation is hard theorem work; reproducing vectors is lower novelty.
- **proposed_new_result:** Independently check the strongest achievable seeded and expanded-key claims in EasyCrypt or an equivalent; attempt a seed-exposure separation or valid standard-model reduction. Reproduce all concrete adversarial vectors and report cross-implementation accept/reject differences.
- **decision_changed:** A valid reduction preserves the seeded format's claim. A separation restricts standard-model LEAK-BIND to expanded keys. Interoperability failures change reject behavior and vectors.
- **data_and_inputs:** Draft -12/-04, ProofFrog models, EasyCrypt export, reference implementations.
- **cpu_feasibility:** Proof checking and vector tests are CPU-only; theorem design dominates.
- **estimated_cpu_hours:** 40-60 for independent checking and vectors; a new proof may take longer.
- **main_risks:** Corrected revision may land first; acknowledged rather than contested; proof engineering uncertain; standard-model separation may require a new assumption; no attack known.
- **falsification_tests:** (1) New revision supplies an accepted argument or narrows claim, resolving issue. (2) Seed is already hidden in the relevant game, making objection inapplicable. (3) A standard reduction succeeds.
- **plausible_citing_communities:** CFRG/TLS/HPKE designers; hybrid-combiner researchers; formal cryptography/proof-assistant groups; PQ KEM implementers.
- **gate_status_guesses:** clock pass/likely; contested acknowledged gap; CPU pass; novelty medium/low; citations pass.
- **kill_or_shelve_reason:** Deprioritize relative to TRIKE/Orbit because it is a mandated correction, not an unresolved scientific contest. Monitor revision; shelve if corrected proofs are accepted before independent work matures.
- **next_action:** Check for a new revision and chair evaluation notes; scope any independent effort to proof verification plus vectors, not a speculative attack.

---

## S7-12

- **candidate_id:** S7-12
- **domain:** Privacy-preserving measurement / VDAF / Prio3 / IRSG poll
- **working_title:** Which distinct Prio3 parameter pairs accept the same report encoding?
- **contested_question:** For which pairs of Prio3 instances with different max_measurement or length but equal encoded measurement size does one report verify under both, and does that acknowledged domain-separation gap warrant a normative fix before RFC publication?
- **current_belief_or_dispute:** draft-irtf-cfrg-vdaf-22 (2026-10-19) Section 9.9 says Prio3 separates circuit families but not instances; aggregators can accept a report from a client who disagrees on max_measurement and length when encoded measurements have the same size. The draft calls this a limitation and notes an application context can harden offline attacks. Round-1 primary review found the IRSG poll due 2026-11-01 remained open on 2026-12-20, and the editor at IETF 127 asked to be told only about anything catastrophic, saying 'we have already shipped.' Datatracker still reports rev -22 in IRSG Poll. The gap is acknowledged; whether it is publication-blocking is a normative disagreement already leaning toward publication.
- **named_deciding_body:** IRSG following CFRG consensus; editors Chris Patton and co-authors.
- **decision:** Approve draft -22 for RFC publication, possibly with normative domain separation.
- **decision_date:** IRSG poll due 2026-11-01 and overdue as of 2026-12-20. Resolution expected days/weeks; inside 12 months if the poll closes.
- **date_confidence:** Poll overdue and imminent; exact ruling date unknown.
- **decision_clock_primary_source:** {title: "draft-irtf-cfrg-vdaf", url: "https://datatracker.ietf.org/doc/draft-irtf-cfrg-vdaf/", publication_date: "rev -22, 2026-10-19; fetched 2026-12-20", relevant_evidence: "Datatracker state In IRSG Poll, poll due 2026-11-01; expiry 2027-02-15."}
- **primary_sources_read:**
  - {citation: "Datatracker API, draft-irtf-cfrg-vdaf", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-vdaf/", date: "fetched 2026-12-20", what_it_establishes: "Rev -22, 2026-10-19, state irsgpoll, expiry 2027-02-15."}
  - {citation: "draft-irtf-cfrg-vdaf-22 Section 9.9", url: "https://www.ietf.org/archive/id/draft-irtf-cfrg-vdaf-22.html", date: "2026-10-19", what_it_establishes: "Explicit circuit-family but not circuit-instance separation; cross-parameter acceptance limitation."}
  - {citation: "Round-1 dossier C1-04", url: "file:///Users/nikolassapalidis/Documents/Codex/2026-12-20/new-chat-2/work/research/2026-12-20-live-clock/scouting/scout1_crypto.md", date: "2026-12-20", what_it_establishes: "Recorded poll due date and IETF 127 editor statement; not independently re-fetched in round 2."}
- **closest_existing_work:** Draft's own limitation; round-1 analysis; VDAF/Prio3 implementation tests. Exhaustive parameter-pair mapping would be a reproducibility note, not a new flaw.
- **priority_and_novelty_assessment:** Hard deadline, but low contestability and likely outcome already known. Publication may proceed regardless, so a paper would be documentation rather than decision-changing research.
- **proposed_new_result:** Enumerate small Prio3SumVec parameter pairs with equal encoded length, run reference report generation and multi-aggregator verification, and tabulate accepted mismatches. Test whether application-context binding removes them. Propose a minimal transcript-binding patch if desired.
- **decision_changed:** A broader-than-documented acceptance class or real deployment collision could motivate a normative fix. Confirming only the documented cases supports a warning note.
- **data_and_inputs:** draft -22, reference implementations, Prio3 circuits and parameter tables.
- **cpu_feasibility:** Strong; small vector generation and verification.
- **estimated_cpu_hours:** 2-10.
- **main_risks:** Already acknowledged; editor signals publication; no empirical disagreement; IRSG may approve before work completes; round 1 already covered it.
- **falsification_tests:** (1) IRSG publishes RFC or closes poll without change. (2) Exhaustive enumeration finds no mismatch beyond Section 9.9. (3) Normative revision already binds instances.
- **plausible_citing_communities:** CFRG/VDAF and privacy-measurement researchers; Prio3/DAP implementers; formal protocol-analysis groups.
- **gate_status_guesses:** clock pass/imminent; contested weak/acknowledged; CPU pass; novelty low; citations medium.
- **kill_or_shelve_reason:** Near miss, not top tier: nearest hard deadline but the gap is conceded and outcome likely publication. Monitor final poll rather than launch a campaign.
- **next_action:** Check IRSG poll closure and final revision; archive only if a normative change or unexpected acceptance behavior appears.

---

## Screened out or not promoted

- **NTPv5:** draft-ietf-ntp-ntpv5-10 (2026-10-29, expires 2027-05-02) is active, but no dated decision or sharply contested quantitative claim was verified. Expiry is administrative. Round-2 search found no equivalent of TRIKE public author response or BBR recorded disagreement.
- **L4S:** active implementation/interop work exists, but no dated final RFC decision or contested quantitative claim was verified in this pass. Not enough primary evidence for a dossier.
- **DNSSEC post-quantum transition:** policy debate exists, but no named body with a dated decision inside 12 months was verified. SAC reports and operational advice are not a scheduled standard choice.
- **Chrome/CQRS generic PQ certificates:** the operative near-term choices are the P-256 cutoff and MTC bootstrap dossiers above; generic PQ X.509 adoption has no nearer dated rule in the primary blog.
- **Fresh December CVE response:** no case was found combining a still-open fix deadline, a contested quantitative exploitability claim, and a CPU-only decisive experiment. OpenSSL already-fixed ECH issue was excluded.

## Bottom line

Only S7-01 has a fresh, externally timed, public disagreement with an inexpensive reproduction path, and even it splits into an acknowledged DFR violation plus an unproven submitted-set recovery claim. S7-02 has the stronger deadline and cleaner measurement but is a design-dependent open question. The MAYO, SQIsign and Li-Tao disputes are scientifically stronger yet do not reach a binding decider inside 12 months. Do not promote any dossier to 10/10.
