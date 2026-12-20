# ROLE A scouting dossier: cryptography, security, privacy standards

Scout date: 2026-12-20. Scope: PQC, CFRG/IETF, NIST, ZK/FHE/MPC, DNSSEC, password hashing.

Method: web search plus direct retrieval of drafts, mail archives, GitHub API/raw files, NIST pages and ePrint abstract pages. URLs below were fetched on 2026-12-20 unless explicitly marked otherwise. ePrint PDFs were sometimes blocked by Cloudflare; metadata and abstracts came from the public ePrint landing pages. ISO pages returned HTTP 403 to curl; ISO status statements are therefore marked as search-index evidence, not directly fetched. No experimental result below has been run: CPU feasibility and hours are estimates.

## Gate legend (provisional)

The prompt names G0-G4 without definitions. This file uses: **G0** named decider plus a decision expected by 2027-12-20; **G1** genuinely contested or unresolved claim; **G2** a CPU-only test can plausibly decide the claim; **G3** novel enough to beat the closest work; **G4** at least three communities have a concrete reason to cite the result. These are scouting guesses, not validated scores.

## Three strongest candidates

1. **C1-01 Ethereum leanVM: 128-bit ROM versus 64-bit QROM before Hegotá.** Exceptional clock, primary-source contradiction between a Q1-2027 "full in-protocol PQAI" target and the implementation README's explicit 64-bit QROM statement, and a cheap exact-arithmetic audit can produce a standards-changing result.
2. **C1-02 NIST FN-DSA fixed-point plan.** NIST publicly proposed fixed-point arithmetic and exact KAT matching on 2026-09-28; the enabling paper says its precision theorem is conditional on partly empirical error bounds. A CPU campaign can find a violating accepted key or certify the margin, directly affecting draft FIPS 206.
3. **C1-03 CFRG hybrid KEMs.** The RG last call closed with mandatory corrections to seeded LEAK-BIND claims and concrete X25519/rejection-sampling behavior. The focused evaluation is pending, the proof gap is explicit, and independent proof checking plus adversarial vectors is CPU-feasible.

**Near miss:** C1-05 VDAF has the nearest hard deadline (IRSG poll overdue), but its cross-parameter gap is acknowledged rather than genuinely disputed. The MAYO candidates are technically among the most contested, but NIST's final selection clock is approximately 2028, outside the strict 12-month gate.

---

## C1-01

- **candidate_id:** C1-01
- **domain:** Applied protocol engineering / hash-based ZK / Ethereum post-quantum migration
- **working_title:** Does leanVM's merged 192-bit WHIR configuration deliver post-quantum soundness for Hegotá?
- **contested_question:** Does the merged leanVM configuration provide the post-quantum knowledge soundness implied by Ethereum's Q1-2027 "full in-protocol PQAI" target, given that its README states only 64-bit QROM soundness and the quoted new bound has a constant term below 2^-128?
- **current_belief_or_dispute:** EF's 2026-12-08 post says it favours Hegotá on mainnet in Q1 2027 and that this "effectively provides full in-protocol PQAI security on the Execution Layer". PR #1160, merged 2026-12-13, moves leanVM to a 192-bit field and advertises "128-bit security". The post-merge README says "128-bit ROM (64-bit QROM) soundness". That is an explicit square-root gap for quantum adversaries. Separately, the PR gives new knowledge-soundness bound `(Q+2^14)/2^128 + (Q+2^14)^2/2^255`; at Q=0 its first term is 2^-114. Whether "128 bits" means field-size shorthand or `-log2(advantage)` is unclear and must be tested against the implementation. These arithmetic implications are my reading of the quoted formulas, not a claim made by EF.
- **named_deciding_body:** Ethereum Foundation / leanEthereum maintainers, with Ethereum core developers for mainnet inclusion.
- **decision:** Freeze the proof-system and query parameters used for Hegotá; retain or replace the 192-bit configuration; qualify the public PQAI security claim.
- **decision_date:** Q1 2027 target for Hegotá mainnet; no fork date or block number verified.
- **date_confidence:** Estimated/target, not confirmed. The blog says "in favor of targeting", not a scheduled upgrade.
- **decision_clock_primary_source:** {title: "Road to PQAI Security", url: "https://blog.ethereum.org/2026/12/08/pqai-2", publication_date: "2026-12-08 (from URL path; page prose says Q1 2027)", relevant_evidence: "The EF is in favor of targeting a release of Hegotá on Mainnet in Q1 2027. This effectively provides full in-protocol PQAI security on the Execution Layer for Ethereum users."}
- **primary_sources_read:**
  - {citation: "leanEthereum/leanVM PR #1160, feat(protocol): 192-bit field, plain WHIR, 128-bit security", url: "https://github.com/leanEthereum/leanVM/pull/1160", date: "created 2026-12-12; merged 2026-12-13", what_it_establishes: "Merged change; gives old and new knowledge-soundness, batching and LeanDA bounds; rationale says leanPCS needs 160 bits while leanVM can stay at 128; says Lean proofs in progress."}
  - {citation: "leanVM README, Security section", url: "https://raw.githubusercontent.com/leanEthereum/leanVM/main/README.md", date: "main branch fetched 2026-12-20", what_it_establishes: "Explicitly claims 128-bit ROM (64-bit QROM) soundness and a 192-bit binary field."}
  - {citation: "ethereum/soundcalc README", url: "https://raw.githubusercontent.com/ethereum/soundcalc/main/README.md", date: "main branch fetched 2026-12-20", what_it_establishes: "Calculator evaluates the interactive IOP under classical round-by-round soundness; correspondence differs for QROM; quantum compilation may be integrated later."}
  - {citation: "Chiesa, Di, Hu, Zheng, How to Prove Post-Quantum Security for Succinct Non-Interactive Reductions", url: "https://eprint.iacr.org/2025/2166", date: "2025 (landing page fetched 2026-12-20)", what_it_establishes: "Post-quantum analogues require state-restoration/QROM analysis; classical ROM bounds do not by themselves establish the QROM claim."}
- **closest_existing_work:** soundcalc calculators for other zkVMs; EF's PR #1160 bound statements; Chiesa et al. on BCS/IOR post-quantum extraction. No independent soundcalc entry or post-merge audit of leanVM was found in this scouting pass.
- **priority_and_novelty_assessment:** Highest priority. Fresh (merged one week ago), hard date pressure, public security-language inconsistency. Novelty is an independent parameter-specific soundness audit and QROM conversion, not another generic proximity-gap paper.
- **proposed_new_result:** An executable bound audit for the exact post-merge verifier: recover deployed query counts and grinding; evaluate every round's classical and QROM advantage at those inputs; check whether the constant term already defeats the 128-bit claim. If it does, derive the minimum field/grinding change and produce a failing parameter report. Also test whether classical round-by-round soundness can be carried through the state-restoration theorem for this exact IOP/BCS use.
- **decision_changed:** A verified sub-128-bit bound or only-64-bit QROM result forces either stronger parameters/repetition or removal of "128-bit security"/"full PQAI" wording before mainnet. A clean audit closes the question and supplies a reusable template.
- **data_and_inputs:** leanVM source at merged commit; soundcalc Python code and reports; PR bound formulas; number of queries, grinding bits, field size, code rate, Merkle/WHIR parameters and recursion depth.
- **cpu_feasibility:** Strong. Formula evaluation and soundcalc are CPU-only; a Rust checkout/build is possible on 8 cores/16 GB. No prover race or large memory needed for the first decisive audit.
- **estimated_cpu_hours:** 20-50.
- **main_risks:** "128-bit" may deliberately mean 128-bit field/ROM convention; the PR may define Q with an offset or other terms not in the body; Hegotá may use a later commit; EF may not claim PQ128 for leanVM itself; Lean proofs are still in progress, so the bound may be provisional.
- **falsification_tests:** (1) Obtain the exact post-merge verifier parameters and show the accepted bound evaluates to at least 2^-128 under the project's own bit-security definition for all deployed Q. (2) Show EF's PQAI claim does not rely on leanVM for quantum security. (3) Find a later commit that already changes field/grinding or README wording. Any one kills the stronger claim.
- **plausible_citing_communities:** hash-based ZK/WHIR and FRI researchers; Ethereum core/PQ migration engineers; PQ SNARK standardization and formal-verification groups.
- **gate_status_guesses:** G0 pass/uncertain (target verified, date not committed); G1 pass (ROM/QROM tension plus sub-2^-128 constant); G2 pass; G3 pass/uncertain; G4 pass.
- **kill_or_shelve_reason:** Do not kill yet. Shelve only if a later commit/config demonstrably supplies PQ128 or the PQAI claim is explicitly out of scope for this proof system.
- **next_action:** Internal reproduction: pull merged source, locate WHIR verifier and grinding/query constants, implement the bound in a standalone script, and compare against README language. Do not post an issue until arithmetic and definitions survive falsification.

---

## C1-02

- **candidate_id:** C1-02
- **domain:** PQC standardization / FN-DSA / implementation correctness
- **working_title:** Are FN-DSA fixed-point precision bounds universal and are 32.64 and 64.64 KAT-equivalent?
- **contested_question:** Are the empirically derived precision bounds for fixed-point Falcon/FN-DSA valid for every accepted key and the query volume NIST intends to standardize, and do the proposed 32.64 and 64.64 variants produce identical known-answer tests?
- **current_belief_or_dispute:** NIST's Ray Perlner proposed on pqc-forum, 2026-09-28, a draft FIPS 206 using fixed point for key generation and signing, with 32.32 keygen and 64.64 signing; NIST said 32.64 should yield equivalent KATs under the paper's keygen recommendations and would be acceptable, though 64.64 is easier to specify. NIST seeks feedback and hopes for a short timeline. ePrint 2026/1531 supplies a C implementation and unconditional boundedness analysis, but its precision theorem is explicitly conditioned on error bounds "derived empirically based on extensive experiments". Exact KAT validation requires a deterministic, universally valid procedure; empirical tails are the unresolved point.
- **named_deciding_body:** NIST PQC team, working with the Falcon submission team, for draft/final FIPS 206.
- **decision:** Adopt one exact fixed-point signing procedure and formats; define accepted KAT-equivalent alternatives and validation requirements.
- **decision_date:** Draft FIPS 206 on a "(hopefully) short timeline"; no publication date found.
- **date_confidence:** Estimated only. The official post confirms intent, not a date.
- **decision_clock_primary_source:** {title: "[pqc-forum] New plan for FN-DSA", url: "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y", publication_date: "2026-09-28 16:27:17", relevant_evidence: "NIST proposes a single KAT-matchable signing procedure, fixed-point keygen/signing, 64.64 for signing, 32.64 possibly equivalent, and asks whether this seems a good plan. It says some later Type-2 techniques need extra keygen checks, which NIST plans to accommodate now."}
- **primary_sources_read:**
  - {citation: "Perlner, New plan for FN-DSA, pqc-forum", url: "https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y", date: "2026-09-28", what_it_establishes: "Official NIST plan and request for feedback; exact KATs, fixed-point formats, future compatible variants."}
  - {citation: "De Almeida Braga, Fouque, Lachguel, Prest, Toward a Secure Fixed-Point Implementation of the Falcon Signature Scheme", url: "https://eprint.iacr.org/2026/1531", date: "approved 2026-07-30", what_it_establishes: "Boundedness proof, modified keygen rejects less than 50% of initial keys, C implementation, but precision analysis partly empirical and theorem conditioned on empirical error bounds."}
  - {citation: "Pornin, A RAM-Efficient Implementation of Falcon", url: "https://eprint.iacr.org/2026/1915", date: "received 2026-09-07; revised 2026-12-12", what_it_establishes: "Alternative RAM-optimized implementation cited by NIST as motivation; demonstrates multiple implementation paths NIST wants to accommodate."}
- **closest_existing_work:** Falcon specification and Pornin's emulated floating point; ePrint 2026/1531; ePrint 2026/1915. NIST's plan is newer than the precision paper and changes the validation target.
- **priority_and_novelty_assessment:** Highest priority. Official standards intent plus a sharply testable gap between "exact KAT" and "partly empirical precision". An adversarial test campaign is a natural independent contribution.
- **proposed_new_result:** Build the fixed-point reference on CPU; independently reproduce the proposed 64.64 and 32.64 formats and, if artifacts exist, the later 64-bit variable-radix Type-2 option; sample accepted keys at the rejection boundary and adversarial signing transcripts; measure maximum observed quantization/error variables against the paper's assumed bounds and convert to Rényi-divergence/security loss. Deliver either a concrete accepted-key/signature counterexample that exceeds a stated error bound, or a certified concentration bound with explicit constants and a KAT-equivalence proof. Any mismatch between 32.64 and 64.64 on the same key, nonce and message is immediately actionable.
- **decision_changed:** A violating key or KAT mismatch forces NIST to fix the format, add keygen rejection thresholds, or drop an accepted alternative before FIPS 206 freezes. A certified bound strengthens the chosen procedure and validation criteria.
- **data_and_inputs:** ePrint 2026/1531 C code and error-bound tables; Falcon/FN-DSA keygen and signing code; NIST's proposed formats; KAT generation rules; Gaussian tail parameters; Rényi-divergence condition.
- **cpu_feasibility:** Strong, especially for a negative result. Millions of keygen/sign trials fit an 8-core/16-GB machine. A positive universal statement needs mathematics; Monte Carlo alone cannot prove it. Finding one violating accepted key is decisive and CPU-feasible if the empirical margin is thin.
- **estimated_cpu_hours:** 60-160.
- **main_risks:** The empirical bound may have a very large safety factor; rare-tail search may find nothing; source/licence availability; the precise theorem assumptions and rejection thresholds need careful reading; 32.64 equivalence may hold only under a restricted keygen and nonce model.
- **falsification_tests:** (1) Reproduce the stated error maxima and show an explicit analytical tail bound below the assumed threshold for all accepted keys. (2) Exhaustively or algebraically verify boundedness for the finite key format. (3) Show 32.64 and 64.64 always yield the same KAT under NIST's precise conditions. Positive results here weaken novelty but settle the standard question.
- **plausible_citing_communities:** NIST/Falcon implementers; embedded HSMs, smart cards and constant-time engineers; TLS/PKI and code-signing deployments; formal-methods/verified-implementation groups.
- **gate_status_guesses:** G0 pass/uncertain (short timeline, no date); G1 pass; G2 pass for a counterexample, uncertain for a universal proof; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Not for shelving. Downgrade only if NIST publishes a final FIPS 206 with a proof that removes empirical dependence before testing starts.
- **next_action:** Obtain the 2026/1531 artifact and full PDF through an allowed mirror; extract the exact conditional precision claim and constants; design boundary-key sampling. Track the pqc-forum thread for draft FIPS 206.

---

## C1-03

- **candidate_id:** C1-03
- **domain:** CFRG / hybrid PQ/T KEMs / formal provable security
- **working_title:** Seeded hybrid KEMs: can CG/CK retain standard-model LEAK-BIND when the seed is exposed?
- **contested_question:** Do the seeded CG and CK constructions in draft-irtf-cfrg-hybrid-kems-12 establish their advertised standard-model LEAK-BIND security once the decapsulation key exposes the shared seed, and if not what precise assumption or restricted claim is justified?
- **current_belief_or_dispute:** The 2026-07-24 controlling CFRG chair determination found rough consensus to continue toward publication only with mandatory corrections. It says the PRG bridge used for seeded CG/CK binding is invalid in LEAK-BIND because the adversary receives the decapsulation key, which in the primary format is the seed and lets it recompute PRG output. The draft must limit the bridge to games where the seed is hidden or supply another argument. Stebila and Steckel's 2026-07-22 report found no attacks but could prove seeded CG/CK LEAK-BIND only in the ROM, not the standard model. The same determination requires concrete fixes for all-zero X25519 output, explicit-rejection propagation, P-curve rejection sampling and stronger negative tests. Disagreement remains about the supported security statement, not whether an attack is known.
- **named_deciding_body:** CFRG chairs, with focused evaluation involving the Crypto Review Panel as needed, then IRTF Chair review.
- **decision:** Accept revised source/diffs/test material and decide whether corrected claims support advancement to the IRTF Chair; no second full RGLC presently planned.
- **decision_date:** Expected before/around IETF 128; drafts expire 2027-01-07. No announced decision date verified.
- **date_confidence:** Estimated. The clock is active and short, but the chairs only committed to a focused evaluation.
- **decision_clock_primary_source:** {title: "Conclusion of RG Last Call on draft-irtf-cfrg-hybrid-kems and draft-irtf-cfrg-concrete-hybrid-kems", url: "https://mailarchive.ietf.org/arch/msg/cfrg/v9fEHQj3QTUpdu72AzjyyrY4j2g/", publication_date: "2026-07-24 10:52 UTC", relevant_evidence: "Revision -12 will not be sent to IRSG unchanged; mandatory corrections include seeded CG/CK LEAK-BIND, ElementToSharedSecret, GenerateKeyPair/DeriveKeyPair distributions, explicit rejection; concrete X25519 all-zero output and vectors require fixes; focused evaluation follows."}
- **primary_sources_read:**
  - {citation: "CFRG chairs, RGLC conclusion", url: "https://mailarchive.ietf.org/arch/msg/cfrg/v9fEHQj3QTUpdu72AzjyyrY4j2g/", date: "2026-07-24", what_it_establishes: "Controlling determination, mandatory corrections and focused-evaluation procedure."}
  - {citation: "Stebila and Steckel, A machine-checked analysis of the four hybrid KEM combiners", url: "https://raw.githubusercontent.com/ProofFrog/examples/main/applications/cfrg-hybrid-kems/REPORT-CFRG-20260722.md", date: "2026-07-22", what_it_establishes: "57 ProofFrog proofs, no attack; F1 says CG-seeded and CK-seeded LEAK-BIND only ROM; F2 strong-DH encoding mismatch; F3 keygen equivalence; F4 rejection not modeled; 28/57 proofs accepted in EasyCrypt as of that date."}
  - {citation: "IETF Datatracker, draft-irtf-cfrg-hybrid-kems", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-hybrid-kems/?format=json", date: "rev -12, 2026-07-24; fetched 2026-12-20", what_it_establishes: "Still rev -12 and waiting for document shepherd at scouting time; no corrected revision appeared."}
  - {citation: "IETF Datatracker, draft-irtf-cfrg-concrete-hybrid-kems", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-concrete-hybrid-kems/?format=json", date: "rev -04, 2026-07-24; fetched 2026-12-20", what_it_establishes: "Concrete document remains at last-call revision."}
- **closest_existing_work:** Draft's own proofs; Stebila/Steckel ProofFrog models; CHT/CDM binding notions. The closest contribution is repairing or refuting F1 and reproducing F2-F4, not inventing hybrid KEMs.
- **priority_and_novelty_assessment:** High. Publication-blocking formal claim with a named correction deadline. Independent EasyCrypt/proof checking and an adversarial concrete test suite are publishable and immediately usable by CFRG. Novelty is moderate because the gap is already identified; decisive closure is the value.
- **proposed_new_result:** Provide a seed-exposure game separation or a valid standard-model reduction for seeded CG/CK binding under an explicit component assumption. If neither holds, prove the strongest achievable statement and show that only expanded-key format gets the advertised standard-model LEAK-BIND guarantee. In parallel, implement all three concrete instances and adversarial vectors for non-contributory X25519 output, rejection-sampling exhaustion and malformed encodings; report cross-implementation accept/reject disagreement.
- **decision_changed:** A valid new argument allows the seeded primary format to retain its claim. A separation or confirmed proof gap forces the standard to restrict the guarantee to expanded keys or add a named assumption. Interoperability failures change normative reject behavior and test vectors.
- **data_and_inputs:** draft -12 and concrete -04 source; ProofFrog models/proofs; EasyCrypt exporter; reference implementations and generated vectors; X25519/P-256/P-384 component KEMs and ML-KEM.
- **cpu_feasibility:** Good. ProofFrog/EasyCrypt checking and C/Rust/Python test-vector reproduction need no accelerator. The difficult part is theorem design, not compute.
- **estimated_cpu_hours:** 40-120, dominated by proof engineering and independent code review.
- **main_risks:** Chairs may publish corrected revisions before a solo result; no attack exists, so "break" language is inappropriate; standard-model separation may be impossible without a new assumption; ProofFrog is a prototype with a large trusted base; explicit rejection was not modeled.
- **falsification_tests:** (1) Inspect a new draft revision and check whether authors already supplied an accepted standard-model argument. (2) Ask whether the claimed model already hides the seed from the LEAK-BIND adversary; if yes the criticism is misapplied. (3) Try to derive a reduction from a standard PRG/PRF assumption; success weakens the negative thesis. (4) Test whether all-zero output is unreachable for conforming ML-KEM+X25519 keys; adversarial non-contributory inputs must be checked precisely.
- **plausible_citing_communities:** CFRG and TLS/HPKE protocol designers; PQ migration and hybrid-combiner researchers; formal cryptography/proof-assistant communities; implementers of X-Wing-like KEMs.
- **gate_status_guesses:** G0 uncertain/pass (active, expiry known, no exact decision date); G1 pass; G2 pass; G3 uncertain/medium; G4 pass.
- **kill_or_shelve_reason:** Not yet. Reassess immediately on a new revision or IRTF Chair submission.
- **next_action:** Monitor draft revisions/PRs daily near the January expiry; reproduce ProofFrog results from a clean checkout; isolate the exact seed-exposed games and formalize the strongest supported statement.

---

## C1-04

- **candidate_id:** C1-04
- **domain:** Privacy standards / verifiable distributed aggregation / Prio3
- **working_title:** Prio3 cross-parameter report confusion: harmless deployment assumption or publication-blocking domain-separation defect?
- **contested_question:** Does draft-irtf-cfrg-vdaf-22 prevent a Prio3 report generated for one circuit instance from verifying under aggregators that use different `max_measurement` or `length`, and should publication require binding all circuit parameters into the computation's domain separation?
- **current_belief_or_dispute:** Section 9.9 of draft -22 explicitly says Prio3 separates circuit families but not instances: aggregators can accept a Prio3SumVec report from a client who disagrees on `max_measurement` and `length` when encoded measurements have the same size, because circuit parameters are not bound. The draft treats this as a limitation, not a vulnerability; it also says adding an application context hardens offline attacks. The IRSG poll was due 2026-11-01 yet remained open on 2026-12-20. At IETF 127 the editor asked to be told if there was anything catastrophic and otherwise said "we've already shipped", indicating publication is imminent. The unresolved question is whether the acknowledged gap is acceptable interoperability ambiguity or a robustness/verifiability defect that warrants a last-minute normative change.
- **named_deciding_body:** Internet Research Steering Group (IRSG), following CFRG consensus; editors Chris Patton and co-authors.
- **decision:** Approve draft-irtf-cfrg-vdaf-22 for RFC publication, possibly with a normative domain-separation change.
- **decision_date:** IRSG poll due 2026-11-01 and overdue; decision expected days/weeks, almost certainly inside 12 months if the poll resolves.
- **date_confidence:** Estimated timing, but primary source confirms poll state and past due date.
- **decision_clock_primary_source:** {title: "Verifiable Distributed Aggregation Functions draft-irtf-cfrg-vdaf-22", url: "https://datatracker.ietf.org/doc/draft-irtf-cfrg-vdaf/", publication_date: "rev -22 dated 2026-10-19; page fetched 2026-12-20", relevant_evidence: "Datatracker IRTF state: In IRSG Poll, due date 2026-11-01 00:00 PDT. Datatracker API rev -22, time 2026-10-19, expiry 2027-02-15, state irsgpoll."}
- **primary_sources_read:**
  - {citation: "IETF Datatracker API, draft-irtf-cfrg-vdaf", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-vdaf/?format=json", date: "rev -22, 2026-10-19; fetched 2026-12-20", what_it_establishes: "Revision, title, expiry and IRSG poll state."}
  - {citation: "draft-irtf-cfrg-vdaf-22, sections 9.7-9.9", url: "https://www.ietf.org/archive/id/draft-irtf-cfrg-vdaf-22.txt", date: "2026-10-19 / draft dated August 2026", what_it_establishes: "Joint-randomness offline attacks and domain separation; explicit Prio3SumVec max_measurement/length mismatch limitation; weak parameters must be disabled."}
  - {citation: "IETF 127 CFRG minutes", url: "https://datatracker.ietf.org/doc/minutes-127-cfrg/", date: "meeting 2026-11-18; minutes updated 2026-11-23", what_it_establishes: "Editor: "Let us know if there is anything catastrophic, but if not, we have already shipped" [typos normalized]; confirms imminent-publication context."}
- **closest_existing_work:** DPRS23 analysis cited in draft; application-context and algorithm-ID domain separation already added in earlier revisions; standard VDAF test vectors cover matching configurations, not adversarial cross-parameter acceptance.
- **priority_and_novelty_assessment:** High urgency, medium novelty. The gap is acknowledged, so the contribution must demonstrate concrete consequences and a minimal fix rather than merely rediscover the sentence. A clean cross-configuration witness is highly citable because it is executable and timed to an open poll.
- **proposed_new_result:** Implement two Prio3SumVec configurations with the same encoded measurement size but different `length` and `max_measurement`; construct one report that passes both verifiers under the same context and verify whether resulting shares can be aggregated by the mismatched aggregators. Quantify whether the mismatch causes only semantic disagreement or breaks soundness/privacy assumptions. Then specify a backward-compatible or versioned DST binding of variant ID plus all circuit parameters and rerun vectors.
- **decision_changed:** A verified accepted cross-parameter report with security or correctness impact forces a DST/version fix or an explicit deployment-profile requirement before RFC. If impact is purely semantic and deployment context already binds parameters, the result supports publication with clarified guidance.
- **data_and_inputs:** draft -22 Python pseudocode and test vectors; Prio3SumVec parameters; XOF/domain-separation tag; DAP task context conventions; two reference implementations if available.
- **cpu_feasibility:** Strong. Small field arithmetic and proof verification are trivial on 8 cores/16 GB. Most time is careful reference implementation and impact analysis.
- **estimated_cpu_hours:** 30-80.
- **main_risks:** The draft already discloses the behavior; editors may call it out of scope because aggregators must configure tasks consistently; application context could include parameters by deployment convention; changing DST at IRSG poll may be too late; mismatch may have no meaningful security consequence.
- **falsification_tests:** (1) Check whether an implementation-required parameter serialization or task ID already includes `length` and `max_measurement`. (2) Demonstrate the two encodings cannot coincide for the claimed parameter pairs. (3) Show mismatched acceptance never changes the aggregate semantics or soundness claim. (4) Check whether a newer revision already binds circuit parameters.
- **plausible_citing_communities:** DAP/secure-aggregation implementers; differential-privacy and telemetry system designers; MPC/VDAF researchers; IETF privacy/security reviewers.
- **gate_status_guesses:** G0 pass (poll overdue); G1 uncertain/pass (unresolved, not disputed); G2 pass; G3 medium; G4 pass.
- **kill_or_shelve_reason:** Do not shelve before inspecting the final poll disposition. Kill the security framing if only semantic ambiguity exists; preserve as an implementation-verification result only if there is concrete impact.
- **next_action:** Build the smallest Prio3SumVec witness from the draft pseudocode; inspect final IRSG comments/revision; avoid posting until a reproducible mismatch is established.

---

## C1-05

- **candidate_id:** C1-05
- **domain:** PQC multivariate signatures / NIST additional signatures Round 3 / MAYO
- **working_title:** Ostuzzi's geometric forgery attack versus MAYO Round-3 MAYO2: is the Level-I parameter 3 bits short?
- **contested_question:** Does Ostuzzi's structural forgery cost estimate for Round-3 MAYO2 reduce its concrete security below NIST Level I by about 3 bits once the MAYO team's cost model and parallelization assumptions are applied?
- **current_belief_or_dispute:** The official Round-3 MAYO specification (PDF created 2026-09-01) lists MAYO2 as a Level-I set with `(n,m,o,k,q)=(86,64,13,5,16)`. Its changelog says MAYO2 was changed from n=82 to n=86 after private notification of a new Schur/Macaulay-type attack, that details were unavailable at submission, and that the attack was not included in the security analysis. Ostuzzi's 2026-09-30 preprint says geometric whipping cancellations plus pseudo-oil and multi-target reductions lower estimated R3 security by roughly 6, 4 and 2 bits for MAYO1, MAYO2 and MAYO3, bringing MAYO2 below its requirement by 3 bits. I did not verify a primary MAYO-team rebuttal; a secondary search snippet reported a cost-model objection, so that objection is unverified. The conflict is between the submission's security estimate and a newer structural attack estimate.
- **named_deciding_body:** NIST PQC additional-signatures evaluation, with the MAYO submission team deciding whether to tweak/withdraw parameters.
- **decision:** Retain MAYO2 at Level I, increase parameters again, or remove it from the submission; NIST decides which candidates advance after Round 3.
- **decision_date:** NIST announced Round 3 on 2026-05-14 and expected evaluation to last approximately two years, implying final selection around mid-2028; a 7th conference is planned for late spring/early summer 2027. No official parameter-response deadline found.
- **date_confidence:** Final NIST decision outside strict 12-month window (estimated from official "approximately two years"). Team response before the 2027 conference is plausible but unconfirmed.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round of the Additional Digital Signatures for the PQC Standardization Process", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14 (created 2026-05-13)", relevant_evidence: "Nine candidates including MAYO; updated specs and implementations may be submitted; third phase expected to last approximately two years; 7th NIST PQC conference planned late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "MAYO Round 3 Version specification", url: "https://pqmayo.org/assets/specs/mayo-round3.pdf", date: "PDF creation 2026-09-01; site current in 2026", what_it_establishes: "MAYO2 R3 parameters, Level I target, security margins, explicit changelog about n=82 to n=86 and unknown new attack at submission."}
  - {citation: "Massimo Ostuzzi, Geometric Forgeries: Structural Cryptanalysis of MAYO", url: "https://eprint.iacr.org/2026/2247", date: "approved 2026-09-30", what_it_establishes: "Abstract claims R3 reductions about 6/4/2 bits and MAYO2 below required security by 3 bits."}
  - {citation: "NIST Round 3 Additional Signatures project page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "Official comment process and candidate list; HAWK marked withdrawn."}
- **closest_existing_work:** MAYO Round-3 changelog and security analysis; Pseudo-Oil Attack (ASIACRYPT 2026) cited by Ostuzzi; Schur-Macaulay line of attacks (C1-06). Ostuzzi extends the geometry/forgery side rather than only key recovery.
- **priority_and_novelty_assessment:** Technically very high, clock-gated. Direct challenge to a named NIST parameter with an explicit bit deficit. Novelty is in independent reproduction and adjudication of cost assumptions; merely restating the abstract adds nothing.
- **proposed_new_result:** Independently implement the geometric forgery reduction at toy MAYO parameters to verify each algebraic step and success probability, then extract exact exponents, memory and sequential depth for MAYO2 R3. Compare three cost models: RAM random-access, parallel matrix-vector work, and sequential-depth constraints. Deliver a signed cost table and either reproduce the 3-bit deficit or show the attack costs more than claimed under NIST's usual parallel-RAM accounting.
- **decision_changed:** A confirmed deficit forces MAYO2 parameters upward or its withdrawal from Level I. A confirmed overestimate restores the submission's claim and supplies the missing cost-model rebuttal.
- **data_and_inputs:** Official R3 MAYO spec/reference code; Ostuzzi paper and any artifact; toy `(n,m,o,k,q)` instances; Pseudo-Oil Attack; bit-cost conventions from MAYO's prior wedge-attack footnote.
- **cpu_feasibility:** Moderate. Toy end-to-end forgeries and symbolic exponent accounting are CPU-only. Running the real MAYO2 attack is cryptographically infeasible; a decisive result is about verifying the reduction/cost model, not recovering a real key. Large toy linear algebra may need careful memory control.
- **estimated_cpu_hours:** 60-140.
- **main_risks:** Paper artifact may be incomplete or expensive; cost-model disagreement can be subjective; attack might not be a full end-to-end forgery under the exact MAYO transform; final NIST decision is outside 12 months; primary team rebuttal not yet verified.
- **falsification_tests:** (1) Find a flaw in the descent, pseudo-oil combination or target-rescaling probability at toy size. (2) Show the dominant operation cannot be parallelized as assumed, raising total cost above 2^128. (3) Show MAYO already submitted a newer R3 revision changing MAYO2 again. (4) Verify that "below by 3 bits" compares against the correct NIST Level-I accounting, not a different baseline.
- **plausible_citing_communities:** NIST PQC signature evaluators; multivariate/UOV cryptanalysts; embedded signature implementers; PQ parameter-selection and security-estimation researchers.
- **gate_status_guesses:** G0 fail/uncertain (final selection ~2028); G1 pass; G2 uncertain/pass for cost-model adjudication; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Strong technical candidate but fails strict clock unless the operative decision is framed as the MAYO team's interim response, for which no public deadline was verified. Keep as high-value second wave.
- **next_action:** Obtain full paper/artifacts; verify whether a MAYO team response or newer spec exists; implement the smallest toy forgery before investing in real-parameter cost calculation.

---

## C1-06

- **candidate_id:** C1-06
- **domain:** Multivariate cryptanalysis / UOV-family parameter sets
- **working_title:** Which Round-3 MAYO/QR-UOV parameter rows actually fail after the extended Schur-Macaulay attack?
- **contested_question:** Do the new multigraded truncated-polynomial rank predictions truly lower the specified Round-3 MAYO/QR-UOV parameter rows below NIST Levels III or V, or are the failures confined to optional alternating rows that no submission relies on?
- **current_belief_or_dispute:** The 2026-11-17 revision of Li and Tao claims reductions up to 61 bits for selected additional MAYO parameter sets, improvements for selected QR-UOV sets, and says "certain alternating parameters provided by authors in MAYO fail to meet NIST security level III and V." Its Hilbert-series and structured-rank predictions underpin complexity. Merz and Ran's earlier 2026-09-26 Schur-Macaulay paper already removed the exterior-algebra threshold, discarded/re-sized a prospective R3 MAYO2 after disclosure, and said seven of eleven SNOVA R2 sets fall below claimed security. The later abstract is careful about "selected"/"alternating" sets, so impact on the four named main MAYO sets is not established by the abstract alone. I did not fetch the full paper or an artifact.
- **named_deciding_body:** NIST additional-signatures evaluators and MAYO/QR-UOV submission teams.
- **decision:** Whether affected rows are withdrawn or repaired, and whether rank predictions become accepted attack estimates.
- **decision_date:** Same NIST Round-3 clock as C1-05: final evaluation approximately two years from 2026-05-14, with a 2027 conference checkpoint.
- **date_confidence:** Estimated; outside strict 12-month window for final selection.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round...", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "Third phase expected approximately two years; 7th conference late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Peigen Li and Siyong Tao, Extending the Schur--Macaulay Framework for UOV Attacks via Truncated Polynomial Algebras", url: "https://eprint.iacr.org/2026/2444", date: "received 2026-10-11; last revised 2026-11-17", what_it_establishes: "Claims up to 61-bit reductions for selected additional MAYO sets and Level III/V failures for certain alternating parameters; abstract only."}
  - {citation: "Simon-Philipp Merz and Lars Ran, Attacking UOV-based Signatures with Schur--Macaulay Matrices", url: "https://eprint.iacr.org/2026/2181", date: "approved 2026-09-26", what_it_establishes: "Earlier attack; disclosure caused a prospective R3 MAYO parameter set to be discarded and parameters increased; claims seven of eleven SNOVA R2 sets below claim."}
  - {citation: "MAYO Round 3 Version", url: "https://pqmayo.org/assets/specs/mayo-round3.pdf", date: "2026-09-01", what_it_establishes: "Main four sets and many optional alternating rows; submission says new attack not yet in its analysis."}
- **closest_existing_work:** Merz-Ran 2026/2181 is direct prior work by the same attack family; Li-Tao extend it. The closest independent contribution is classification and reproduction, not another asymptotic variant.
- **priority_and_novelty_assessment:** Medium-low for a solo researcher unless an affected row is actually deployed. High technical difficulty and fast-moving priority overlap. The useful result is a clear impact matrix, not another attack generalization.
- **proposed_new_result:** Implement the multigraded truncated algebra and rank computation for small instances, validate predicted Hilbert series/ranks against exact elimination; then classify every named R3 MAYO/QR-UOV/SNOVA row into main, alternate, or irrelevant and compute the exact predicted bit cost. Produce a public table showing which rows cross their NIST threshold and whether the four named MAYO sets are untouched.
- **decision_changed:** A main or standardized optional row below target triggers parameter replacement. If only non-submitted alternates fail, the standards decision is unchanged and the result is informative but low-impact.
- **data_and_inputs:** ePrint 2026/2444 and 2181; official MAYO R3 PDF and code; QR-UOV/SNOVA specs; finite fields; degree/truncation parameters; exact Hilbert-series checks.
- **cpu_feasibility:** Uncertain. Toy exact linear algebra is feasible, but the real multigraded quotient dimensions may exceed 16 GB and optimized implementation effort may be large. A cost-model reproduction is more feasible than full rank computation at real parameters.
- **estimated_cpu_hours:** 100-250, with substantial implementation risk.
- **main_risks:** Overlap and scoop risk; papers may already contain artifacts; Hilbert-series conjecture may not be proved; high memory; impact may be limited to optional rows; final NIST clock outside 12 months.
- **falsification_tests:** (1) Verify rank prediction at toy parameters against exhaustive algebra. (2) Locate the exact row names and compare against the official submission table. (3) Show the cost estimate uses a serial model inconsistent with NIST accounting. (4) Check newer revisions/authors' code for corrections.
- **plausible_citing_communities:** Multivariate cryptanalysis; NIST signature evaluation; SNOVA/QR-UOV/MAYO implementers; algebraic cryptanalysis and finite-geometry groups.
- **gate_status_guesses:** G0 fail/uncertain; G1 pass; G2 uncertain; G3 low/uncertain due overlap; G4 pass.
- **kill_or_shelve_reason:** Shelve behind C1-05 unless a named main/standardized row is affected or the authors publish a reproducible rank estimator that a solo researcher can independently falsify.
- **next_action:** Read full 2444 and artifact; extract exact affected rows. If none are main/standardized, stop investing in this branch.

---

## C1-07

- **candidate_id:** C1-07
- **domain:** Isogeny-based PQC / SQIsign / concrete security estimation
- **working_title:** Does Wesolowski's p^(1/3) isogeny-path algorithm change SQIsign Level-I parameters under realistic memory?
- **contested_question:** Under realistic memory limits, does Wesolowski's new supersingular-isogeny algorithm or its van Oorschot-Wiener variant reduce SQIsign's NIST Level-I concrete attack cost below the claimed security, and at what time-memory point does it first beat prior p^(1/2) attacks?
- **current_belief_or_dispute:** Wesolowski's 2026-07-23 preprint proves time and memory `p^(1/3+o(1))` under a plausible smoothness heuristic, asymptotically improving the prior `p^(1/2) log^O(1)(p)` attacks, while explicitly saying concrete parameter impact is unclear due to hidden superpolynomial overhead and huge memory. Mamah's 2026-10-30 revision assesses those costs, says over practical memory ranges the algorithm is expected to improve only at NIST Level I, and that vOW tradeoffs with high parallelization can recover the advantage at higher levels. The abstract gives no simple "below NIST target" verdict; that is the unresolved concrete question.
- **named_deciding_body:** NIST additional-signatures Round-3 evaluation and SQIsign submission team.
- **decision:** Whether SQIsign's Level-I parameters retain adequate margin or must be enlarged.
- **decision_date:** Round 3 expected approximately two years from 2026-05-14; final selection around 2028. No SQIsign parameter-response deadline verified.
- **date_confidence:** Final decision estimated outside 12 months; 2027 conference is only a checkpoint.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round...", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "SQIsign among nine candidates; approximately two-year evaluation; 7th conference late spring/early summer 2027."}
- **primary_sources_read:**
  - {citation: "Benjamin Wesolowski, The supersingular isogeny problem in time and memory p^(1/3+o(1))", url: "https://eprint.iacr.org/2026/1486", date: "approved 2026-07-23", what_it_establishes: "Asymptotic improvement under plausible heuristic; concrete impact expressly unresolved."}
  - {citation: "Maher Mamah, Complexity Analysis and Security Implications of the New Isogeny-Path Algorithm", url: "https://eprint.iacr.org/2026/1821", date: "received 2026-08-27; last revised 2026-10-30", what_it_establishes: "Time-memory assessment, vOW and quantum variants; says practical-memory improvement only at NIST Level I; optimized SageMath implementation claimed; abstract only because PDF blocked."}
  - {citation: "NIST Round-3 page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "SQIsign remains listed in the official Round-3 set."}
- **closest_existing_work:** Wesolowski 2026/1486; prior Delfs-Galbraith/meet-in-the-middle estimates; Mamah's cost model and Sage implementation. The independent result is reproduction and uncertainty quantification, not the asymptotic theorem.
- **priority_and_novelty_assessment:** Medium. High mathematical importance but the concrete gap may be comfortably above target; full parameter modeling is specialized. A clean open-source cost calculator with memory constraints would be citable.
- **proposed_new_result:** Reproduce Mamah's optimized Sage implementation on small/medium instances, validate its runtime/memory extrapolation, and compute exact attack cost for SQIsign Level-I/III/V primes under explicit RAM caps and parallelism. Include vOW and memory-access-cost models and report the crossover point versus p^(1/2) attacks. State whether any realistic cap puts Level I below 128-bit classical work.
- **decision_changed:** A verified Level-I deficit forces a prime/parameter increase. A confirmed comfortable margin resolves the concrete-impact question and calibrates future isogeny parameter choices.
- **data_and_inputs:** SQIsign R3 parameters; Wesolowski/Mamah algorithms; SageMath implementation; smoothness probabilities; memory latency/bandwidth assumptions; vOW parameters; prior Delfs-Galbraith estimates.
- **cpu_feasibility:** Moderate. Sage cost experiments and small claws are CPU-only; no real SQIsign key recovery. Exact extrapolation and memory modeling dominate. 16 GB may be tight for larger validation points.
- **estimated_cpu_hours:** 60-140.
- **main_risks:** PDF/artifact access was blocked from this environment; model assumptions can shift conclusion; asymptotic hidden overhead difficult to bound; attack may be irrelevant at real primes; final NIST clock misses window.
- **falsification_tests:** (1) Reproduce the Sage implementation and show predicted times diverge from measured toy/medium data. (2) Show a standard memory cap puts the new attack above prior best at all levels. (3) Find a revised version retracting or sharply changing estimates. (4) Show SQIsign parameters were already increased in a newer submission.
- **plausible_citing_communities:** Isogeny-based cryptography; NIST PQC signature evaluation; concrete security/parameter-selection researchers; high-performance algorithms and memory-hard cryptanalysis.
- **gate_status_guesses:** G0 fail/uncertain; G1 pass; G2 uncertain; G3 medium; G4 pass.
- **kill_or_shelve_reason:** Shelve as second-wave due final clock and specialized reproduction. Revive if a primary source reports a concrete Level-I deficit or a new SQIsign tweak cites this attack.
- **next_action:** Obtain full 1821 PDF/artifact via authors or mirror; check whether it explicitly reports cost below 2^128 at Level I. Only then commit to reproduction.

---

## C1-08

- **candidate_id:** C1-08
- **domain:** FHE standardization / Ring-LWE concrete security
- **working_title:** Sparse Ring-LWE in FHE standards: do 12 of 16 analyzed parameter sets really miss 128 bits?
- **contested_question:** Do the sparse Ring-LWE parameter sets used by current FHE schemes retain 128-bit classical security under ring-aware hybrid decoding, and which exact standardized/library profiles correspond to the 12 sets reported below target?
- **current_belief_or_dispute:** Hou and Jiang's 2026 paper says algebraic ring structure accelerates the guessing and decoding steps of hybrid decoding, yields a complexity improvement linear in ring dimension N for sparse secrets, and when instantiated under the lattice-estimator attack model improves up to 13 bits. Its headline claim is that 12 of 16 considered parameter sets fall below the 128-bit target. The paper lists sets from several FHE papers. What remains unresolved for standards is the mapping from those tuples to ISO/IEC 28033 parts and shipping library profiles, and whether vendor parameter updates already absorbed the loss. I did not verify that the 16 sets are normative ISO sets; do not assume that. ISO metadata indexed on 2026-12-20 showed Part 4 published 2026-12-14, Part 3 at publication stage 60.00 dated 2026-11-19, Part 2 at DIS close-of-voting stage, and Part 1 at FDIS approval stage. Direct ISO pages returned HTTP 403, so stages/titles are search-index evidence, not full-text review.
- **named_deciding_body:** ISO/IEC JTC 1/SC 27 WG 2 for ISO/IEC 28033; HomomorphicEncryption.org parameter guidance; maintainers of HE libraries and schemes. No single normative remediation docket was verified.
- **decision:** Revise parameter tables/security claims, require denser or larger-ring parameters, or document affected profiles.
- **decision_date:** Part 4 is published; Part 3 is at publication stage 60.00 and Part 2 is at DIS close-of-voting. Completion of Parts 1-3 is plausible in 2027, but no remediation docket or firm completion date was verified.
- **date_confidence:** ISO stages are search-index confirmed; completion and any remediation timing are estimated. G0 is uncertain because Parts 1-3 remain in approval/publication while Part 4 is fixed.
- **decision_clock_primary_source:** {title: "ISO/IEC 28033-4:2026(en), Fully homomorphic encryption, Part 4: Mechanisms for arithmetic based on look-up table evaluation", url: "https://www.iso.org/standard/87641.html", publication_date: "Published Edition 1, 2026-12; publication date 2026-12-14 per indexed Standards Australia record; direct ISO fetch HTTP 403", relevant_evidence: "ISO metadata says Published, technical committee ISO/IEC JTC 1/SC 27, ICS 35.030. It specifies parameter selection for FHE based on LUT evaluation. Companion records: Part 3 stage 60.00 dated 2026-11-19; Part 2 stage 20.60; Part 1 stage 50.00. Search-index evidence only."}
- **primary_sources_read:**
  - {citation: "Jianhua Hou and Haodong Jiang, Careful with the Ring: Enhanced Hybrid Decoding Attacks against Module/Ring-LWE", url: "https://eprint.iacr.org/2026/366", date: "received 2026-02-23; last revised 2026-08-30; CRYPTO 2026 merged article", what_it_establishes: "Ring-aware hybrid decoding, linear-in-N improvement for sparse secrets, implementation records on broken benchmark instances, up to 13-bit improvement and 12/16 analyzed FHE parameter sets below 128; abstract only."}
  - {citation: "ISO/IEC 28033-1 (FDIS), Fully homomorphic encryption, Part 1: General", url: "https://www.iso.org/standard/87638.html", date: "FDIS under development, stage 50.00 approval, stage date 2026-08-27 per ISO search metadata; curl HTTP 403", what_it_establishes: "Not yet published; no parameter-table verification possible."}
  - {citation: "ISO/IEC 28033-3, Fully homomorphic encryption, Part 3: Mechanisms for arithmetic on approximate numbers (CKKS)", url: "https://www.iso.org/standard/87640.html", date: "Under publication, stage 60.00, stage date 2026-11-19 per ISO search metadata; curl HTTP 403", what_it_establishes: "Final publication pending; exact parameter contents not directly verified."}
  - {citation: "ISO/IEC 28033-2 (DIS), Fully homomorphic encryption, Part 2: Mechanisms for arithmetic on integers", url: "https://www.iso.org/standard/87639.html", date: "DIS under development, stage 20.60 close of voting, stage date 2026-08-27 per ISO search metadata; curl HTTP 403", what_it_establishes: "Still in ballot; content may change, but text not accessible."}
- **closest_existing_work:** Prior hybrid-decoding attacks, Lattice Estimator, the CRYPTO 2026 merged article and cited FHE scheme papers. The attack claim is already published; the independent opening is standards/deployment impact and reproducibility.
- **priority_and_novelty_assessment:** High practical impact, medium novelty. A precise crosswalk from paper rows to ISO/library profiles plus independent estimator reproduction would be valuable, but is an audit rather than a new attack. Direct standards remediation timing is weak.
- **proposed_new_result:** Reimplement the estimator extension or obtain authors' artifact; validate the ring-aware speedup first on toy rings against brute-force decoding. For all 16 rows, publish exact parameter tuples, targeted bit level, recomputed best attack cost and deficit. Cross-reference each tuple to ISO 28033 text (if accessible), HomomorphicEncryption.org guidance and current OpenFHE/Lattigo/HEAAN-style configurations. Identify which normative or de facto profiles are actually exposed and whether recent commits fixed them.
- **decision_changed:** A verified exposed tuple in a published or near-final ISO part forces an errata/revision or migration deadline. If all exposed libraries already updated or use dense secrets, the headline does not change standards, only research parameter sets.
- **data_and_inputs:** ePrint 2026/366 and artifact if available; ISO 28033 parts (paid/restricted); scheme specifications and library parameter files; Lattice Estimator cost conventions.
- **cpu_feasibility:** Moderate. Estimator calculations and toy validation fit CPU. Reproducing the new optimized attack on real ring dimensions is infeasible; full artifact may be absent. Access to normative ISO text may require purchase, a non-CPU blocker.
- **estimated_cpu_hours:** 100-220.
- **main_risks:** Mapping to deployed standards may fail; ISO content inaccessible; attack cost depends on secret-distribution assumptions that some libraries disallow; 12/16 may already be known to authors/maintainers; no dated remediation decision.
- **falsification_tests:** (1) Check exact secret distribution of each ISO/library profile; dense or different sparse weights may invalidate the attack premise. (2) Reproduce toy speedup and show the predicted factor is an artifact of the estimator. (3) Inspect current library commits and show every affected tuple was replaced. (4) Verify whether the 16 rows are research proposals only.
- **plausible_citing_communities:** FHE standardization and ISO delegates; HE library/compiler engineers; lattice cryptanalysis and concrete-security estimation; privacy-preserving computation deployment teams.
- **gate_status_guesses:** G0 uncertain (Parts 1-3 still active; Part 4 fixed; no remediation docket); G1 pass at research level, uncertain at standards level; G2 uncertain; G3 medium; G4 pass.
- **kill_or_shelve_reason:** Keep as high-impact audit only if a named published/live ISO or library tuple is affected. Otherwise shelve because normative leverage is limited.
- **next_action:** Obtain full 366 paper/artifact; extract the 16 tuples; ask/search whether any authoritative profile uses them before investing CPU time.


---

## C1-09

- **candidate_id:** C1-09
- **domain:** CFRG encodings / post-quantum PAKE / statistical distance
- **working_title:** Is Kemeleon's t=76 statistical-distance target meaningful for multi-session PAKE security?
- **contested_question:** Does Kemeleon VectorEncode's 2^-76 uniformity target deliver the intended security inside a PAKE whose reduction loses tightness with sessions and password guesses, or should CFRG specify a larger-t PAKE profile?
- **current_belief_or_dispute:** draft-irtf-cfrg-kemeleon-02 sets t=76 and says statistical distance from uniform is at most 2^-76. Section 6 reduces obfuscation to module-LWE and cites GSV24, without a tight concrete PAKE theorem tying t to sessions. IETF 126 minutes (2026-07-24) record Christopher Wood asking about parallel guessing and larger parameters, Scott Fluhrer calling 2^-76 overkill, and Felix Günther welcoming discussion of a more reasonable bound. Search snippets indexed a later thread alleging a cubic NoIC loss and a reply disputing that an attack was real; I did not directly fetch it, so wording/concession is unverified. Draft -02 was unchanged on 2026-12-20.
- **named_deciding_body:** CFRG Kemeleon authors and chairs, before RG Last Call/IRSG.
- **decision:** Keep t=76, lower it, or define a higher-security profile/bound for PAKE uses.
- **decision_date:** No RGLC scheduled in fetched sources; rev -02 is active, expiring 2027-01-04. Next decision likely revision or RGLC in H1 2027, estimated.
- **date_confidence:** Uncertain; no official decision date.
- **decision_clock_primary_source:** {title: "draft-irtf-cfrg-kemeleon-02 / Datatracker", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-kemeleon/?format=json", publication_date: "rev -02, 2026-07-03; expires 2027-01-04", relevant_evidence: "Active RG Document state, no last-call/poll state. IETF 126 minutes record disagreement about parameter size and parallel guessing."}
- **primary_sources_read:**
  - {citation: "draft-irtf-cfrg-kemeleon-02", url: "https://www.ietf.org/archive/id/draft-irtf-cfrg-kemeleon-02.txt", date: "2026-07-03", what_it_establishes: "VectorEncode t=76, statistical-distance claim, MLWE-based obfuscation discussion, PAKE applications."}
  - {citation: "IETF 126 CFRG minutes, Friday session", url: "https://datatracker.ietf.org/meeting/126/materials/minutes-126-cfrg-202607240930-00", date: "2026-07-24", what_it_establishes: "Wood asks about parallel guessing/larger parameters; Fluhrer says 2^-76 overkill; Günther willing to discuss bound."}
  - {citation: "Datatracker draft-irtf-cfrg-kemeleon metadata", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-kemeleon/?format=json", date: "fetched 2026-12-20", what_it_establishes: "Rev -02 still active, no RGLC."}
- **closest_existing_work:** GSV24 original Kemeleon and its PAKE/NoIC analysis; draft uniform encoding. A tight bound or toy multi-session distinguisher is the opening.
- **priority_and_novelty_assessment:** Medium-low. The apparent mismatch may be only proof non-tightness; participants called the concern overstated. A strong contribution needs a real loss.
- **proposed_new_result:** Formalize multi-session/multi-user distinguishing for a PAKE using Kemeleon and state how t enters. On toy ML-KEM-like sizes, measure sample growth across sessions and test additive versus birthday/cubic loss. Recommend minimal t for a PAKE profile and its byte cost. Do not attempt real-parameter distinguishing.
- **decision_changed:** A meaningful real-parameter deficit or protocol attack changes t or adds a PAKE-only profile. A tight bound showing sufficiency supports retaining t=76.
- **data_and_inputs:** draft -02 pseudocode; GSV24; candidate PAKE reductions; ML-KEM dimensions; toy rings with tunable t; session/guess budgets.
- **cpu_feasibility:** Moderate for theory/toy sampling; real-parameter distinguishing is infeasible by design. 8 cores/16 GB suffice for toy simulations, but simulation may not settle a theorem.
- **estimated_cpu_hours:** 30-70.
- **main_risks:** Thread may already be resolved; no concrete attack; non-tight proof does not imply insecurity; PAKE hashing may mask statistical bias; no hard deadline.
- **falsification_tests:** (1) Directly retrieve the full thread and confirm current positions. (2) Derive a reduction where t contributes once/additively and 2^-76 is far below MLWE advantage. (3) Show toy distinguisher follows the simple bound. (4) Check a newer draft.
- **plausible_citing_communities:** CFRG/PAKE designers; post-quantum protocol composition researchers; encoding/uniformity specialists; OPAQUE/CPace implementers considering ML-KEM.
- **gate_status_guesses:** G0 uncertain/fail (no dated decision); G1 uncertain; G2 uncertain; G3 low/medium; G4 pass.
- **kill_or_shelve_reason:** Shelve unless direct retrieval confirms active technical disagreement or a new draft changes t. Not a strong bet for a decisive solo paper.
- **next_action:** Fetch the complete follow-up through a primary archive; read GSV24 exact PAKE bound; proceed only if a concrete protocol-level loss remains open.

---

## C1-10

- **candidate_id:** C1-10
- **domain:** DNSSEC / post-quantum migration / privacy and authentication standards
- **working_title:** Can DS-keyed local PQ validation policy prevent signature-stripping downgrade without changing RFC 6840?
- **contested_question:** Does an opt-in validator policy keyed on the authenticated DS RRset actually prevent a quantum-capable attacker from exploiting signature removal, and is local policy sufficient or must IETF standardize different validation rules?
- **current_belief_or_dispute:** Abley's individual draft -00 (2026-12-18) proposes four phases. Phase 2 dual-signs zones but selective RRSIG omission provides no PQ protection. Phase 3 lets resolvers require PQ for zones whose authenticated DS/trust anchor advertises it, departing from RFC 6840's any-single-valid-path guidance. The draft argues this works only because policy is keyed on DS, not signatures in the response, and only protects names with an unbroken PQ chain to the trust anchor. Phase 4 removes downgrade but leaves unsupported validators unable to validate. The unresolved standards question is whether this local-policy workaround is adequate guidance or whether DNSSEC validation rules need a normative update. The draft is not an adopted DNSOP WG document as of scouting.
- **named_deciding_body:** IETF DNSOP Working Group chairs for adoption, then IETF/IESG for publication. Validator implementers make deployment decisions.
- **decision:** Adopt the transition plan or its policy component; standardize validation-policy behavior versus leaving it deployment-local.
- **decision_date:** No DNSOP milestone or adoption date verified. Draft expires 2027-06-21; an IETF 128/H2-2027 decision is plausible but estimated.
- **date_confidence:** Uncertain; fresh individual draft with no confirmed decision docket.
- **decision_clock_primary_source:** {title: "A Transition Plan for Post-Quantum DNSSEC, draft-jabley-dnsop-pq-dnssec-transition-00", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-jabley-dnsop-pq-dnssec-transition/?format=json", publication_date: "2026-12-18; expires 2027-06-21", relevant_evidence: "Rev -00, individual Internet-Draft, I-D Exists state; no WG adoption state."}
- **primary_sources_read:**
  - {citation: "A Transition Plan for Post-Quantum DNSSEC", url: "https://www.ietf.org/archive/id/draft-jabley-dnsop-pq-dnssec-transition-00.txt", date: "2026-12-18", what_it_establishes: "Four phases; DS-keyed local policy departs RFC6840 sections 5.4/5.11; phase-by-phase security limitations."}
  - {citation: "Datatracker draft-jabley-dnsop-pq-dnssec-transition", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-jabley-dnsop-pq-dnssec-transition/?format=json", date: "fetched 2026-12-20", what_it_establishes: "Individual draft status and expiry."}
- **closest_existing_work:** RFC 6840 validation guidance; SAC137 (cited by draft, not independently read); selective-RRSIG and local-signing-policy companion drafts cited by Abley. No implementation experiment found in this pass.
- **priority_and_novelty_assessment:** Medium-high. Fresh, operationally important, CPU-testable. Novelty is an executable downgrade test and cross-validator behavior matrix, not another transition essay.
- **proposed_new_result:** Build an authoritative DNS testbed with a dual-signed zone (traditional plus ML-DSA where supported). Strip PQ signatures from UDP responses. Measure stock and prototype-policy resolvers: acceptance path, fallback, response size, retry behavior, and whether policy triggers on DS or response contents. Test strip, DS alteration, multi-signer and missing-signature cases. Publish an open corpus and minimal patch for one validator.
- **decision_changed:** A bypass in DS-keyed enforcement weakens the draft core claim; a working policy and interoperability matrix supports adoption as guidance. Evidence that stock resolvers cannot deploy it may motivate normative protocol work.
- **data_and_inputs:** signed test zones; DNSSEC algorithm code points; authoritative/recursive implementations; packet captures; DS/DNSKEY/RRSIG variants; policy hooks.
- **cpu_feasibility:** Strong. Local authoritative/recursive servers and packet generation fit CPU. No Internet-scale measurement needed for a decisive lab result; optional small scans need care.
- **estimated_cpu_hours:** 20-50.
- **main_risks:** Draft may never be adopted; stock validators lack PQ algorithm support; root/chain not PQ; policy may be straightforward; lab result may confirm the draft without changing standards.
- **falsification_tests:** (1) Show policy can be triggered by response signatures rather than DS, enabling silent fallback. (2) Show no unmodified validator can express it. (3) Check a newer DNSOP-adopted document supersedes this draft. (4) Show selective omission cannot create a security gap under the stated attacker.
- **plausible_citing_communities:** DNS operators and registries; recursive-resolver implementers; IETF DNSOP/security area; PKI and PQ-migration researchers.
- **gate_status_guesses:** G0 uncertain/fail (individual draft, no docket); G1 pass/unresolved; G2 pass; G3 medium; G4 pass.
- **kill_or_shelve_reason:** Keep as a practical second-tier candidate. Shelve if DNSOP does not adopt any PQ transition work or if the experiment only repeats the draft claims.
- **next_action:** Check DNSOP agenda/state for adoption; identify ML-DSA DNSSEC code point and one validator extension point; build the smallest signed-zone harness.

---

## C1-11

- **candidate_id:** C1-11
- **domain:** NIST HQC standardization / implementation security
- **working_title:** Should FIPS 207 permit cached expanded HQC decapsulation keys or require regeneration from the 32-byte seed?
- **contested_question:** Does permitting implementations to cache an expanded HQC decapsulation key preserve the seed-only security and validation story, or should the standard require regeneration on every decapsulation?
- **current_belief_or_dispute:** draft-na-cfrg-hqc-pqc-00, published 2026-12-04, says NIST has not yet published FIPS 207 and is based mostly on HQC spec v5.1 (2026-11-09). HQC v5.1 decapsulation key is a 32-byte seed; decapsulation must regenerate the key pair, adding keygen cost. The draft says implementations MAY cache the expanded key, MUST generate it from the seed, MUST protect it like the seed, and MUST NOT import/export it as a replacement for the seed. Table 4 gives keygen/decapsulation costs that show the performance incentive. The unresolved implementation/standards choice is whether cache is an acceptable internal optimization or creates secret residency, validation and side-channel risks that FIPS 207 should avoid.
- **named_deciding_body:** NIST for FIPS 207; CFRG/implementers for security guidance.
- **decision:** FIPS 207 key format and whether expanded caching is permitted, prohibited or constrained.
- **decision_date:** FIPS 207 not published as of draft date 2026-12-04; expected inside 12 months but no date verified.
- **date_confidence:** Estimated only.
- **decision_clock_primary_source:** {title: "Hamming Quasi-Cyclic (HQC) Security Considerations, draft-na-cfrg-hqc-pqc-00", url: "https://www.ietf.org/archive/id/draft-na-cfrg-hqc-pqc-00.txt", publication_date: "2026-12-04", relevant_evidence: "At the time of writing, NIST has not published FIPS 207 yet; document based on HQC v5.1 (2026-11-09); section 5.11.1 explicitly permits cached expanded decapsulation key."}
- **primary_sources_read:**
  - {citation: "draft-na-cfrg-hqc-pqc-00", url: "https://www.ietf.org/archive/id/draft-na-cfrg-hqc-pqc-00.txt", date: "2026-12-04", what_it_establishes: "FIPS 207 unpublished; seed format; caching permission and constraints; timing-attack requirements; Table 4 cycle costs."}
  - {citation: "Datatracker draft-na-cfrg-hqc-pqc", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-na-cfrg-hqc-pqc/?format=json", date: "rev -00, 2026-12-04; fetched 2026-12-20", what_it_establishes: "Individual draft, active, expires 2027-06-07."}
- **closest_existing_work:** HQC v5.1 changelog (cited in draft, not separately fetched); SP 800-227 key-management guidance cited for cache protection. No independent cache benchmark/security audit found.
- **priority_and_novelty_assessment:** Medium-low. Timely and CPU-testable, but more implementation guidance than a decisive contested cryptographic claim. Best output is a benchmark and concrete cache contract.
- **proposed_new_result:** Implement HQC v5.1 reference on CPU and benchmark cold seed-to-key regeneration per decapsulation versus cached expanded keys for HQC-1/3/5, including memory bandwidth and secret-key zeroization. Audit serialized key import/export and consistency checks, and measure cache residency under realistic server concurrency. Propose a precise cache contract or show seed-only latency is operationally acceptable.
- **decision_changed:** A material DoS amplification or cache-leak vector changes FIPS/security guidance; negligible overhead or enforceable cache isolation supports the MAY language.
- **data_and_inputs:** HQC v5.1 reference code; draft Table 4 (HQC-1 keygen 75k, decap 375k; HQC-3 175k/812k; HQC-5 355k/1624k cycles on i7-11850H AVX2); server request rates; cache/zeroization implementations.
- **cpu_feasibility:** Strong for benchmark and functional audit. Physical power/EM/fault validation is not CPU-only and is not needed for the cache tradeoff.
- **estimated_cpu_hours:** 40-90.
- **main_risks:** FIPS 207 may choose seed-only and moot the question; cache is already forbidden as import/export replacement; performance result may be straightforward; security impact needs physical leakage beyond CPU-only evidence.
- **falsification_tests:** (1) Show FIPS 207 already prohibits cache. (2) Show regeneration cost is negligible at target service rates. (3) Show cache cannot be protected/zeroized under the proposed API. (4) Find a concrete interoperability failure caused by MAY.
- **plausible_citing_communities:** HQC/TLS/HPKE implementers; FIPS 140-3 module and HSM engineers; side-channel/key-management researchers.
- **gate_status_guesses:** G0 uncertain (FIPS timing unknown); G1 uncertain; G2 pass for engineering claim, uncertain for security; G3 low/medium; G4 pass.
- **kill_or_shelve_reason:** Shelve as lower-priority engineering audit unless FIPS 207 draft requests comment on cache behavior.
- **next_action:** Monitor NIST FIPS 207 release; obtain HQC v5.1 reference and benchmark cache versus regeneration before writing any critique.

---

## C1-12

- **candidate_id:** C1-12
- **domain:** NIST additional signatures / fault injection / embedded implementation security
- **working_title:** Do MQOM, SDitH and FAEST Round-3 implementations survive clock faults after the corrected omitted-value attack?
- **contested_question:** Do Round-3 reference implementations of MQOM, SDitH and FAEST provide meaningful clock-fault protection once the hash-bound omitted value tests secret guesses, and which countermeasure is sufficient?
- **current_belief_or_dispute:** Abdelmonem and Raddum (2026-11-27) report full-key recovery on all three schemes using clock glitches on an STM32F405 running Round-3 reference code. The common target is proof evaluation: a value omitted from the signature is still bound through a hash, letting an attacker test guesses about secret material from faulty signatures. The paper corrects earlier MQOM fault analysis that assumed the omitted value was available. No NIST or team countermeasure decision was found. The open question is whether research-code vulnerability implies deployed variants need mandatory countermeasures.
- **named_deciding_body:** NIST additional-signatures evaluation and MQOM/SDitH/FAEST submission teams.
- **decision:** Require fault countermeasures, revise implementation guidance, or treat the attacks as out of scope for reference code.
- **decision_date:** Final Round-3 decision approximately 2028; no countermeasure deadline verified. Conference checkpoint in 2027.
- **date_confidence:** Estimated, outside strict 12-month final-decision window.
- **decision_clock_primary_source:** {title: "Nine Candidates Advance to the Third Round...", url: "https://csrc.nist.gov/news/2026/nist-advances-9-candidates-to-the-3rd-round-of-pqc", publication_date: "2026-05-14", relevant_evidence: "MQOM, SDitH and FAEST listed; approximately two-year evaluation; 2027 conference checkpoint."}
- **primary_sources_read:**
  - {citation: "Mohamed Abdelmonem and Håvard Raddum, Faulting the Proof: Key Recovery Attacks on MQOM, SDitH and FAEST", url: "https://eprint.iacr.org/2026/3064", date: "approved 2026-11-27", what_it_establishes: "Practical clock-glitch key recovery on STM32F405 against all three R3 reference implementations; hash-bound omitted value; correction to earlier MQOM analysis."}
  - {citation: "NIST Round-3 project page", url: "https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures", date: "fetched 2026-12-20", what_it_establishes: "All three remain in official Round-3 list."}
- **closest_existing_work:** Earlier MQOM fault analysis corrected by this paper; generic MPC/VOLE-in-the-head fault literature. The new contribution already demonstrates hardware attacks, so a solo CPU-only follow-up has little room.
- **priority_and_novelty_assessment:** High real-world importance, low fit for this operator. Any useful new result needs physical fault injection or a new formal countermeasure proof; CPU-only reproduction of the attack is not decisive.
- **proposed_new_result:** CPU-only version: build a software fault-injection emulator to locate candidate instruction windows and test masking/duplicate-computation countermeasures against the published fault model. Decisive version requires STM32 hardware: reproduce key recovery, measure glitch success, then verify countermeasure under the same setup.
- **decision_changed:** A hardware-validated countermeasure changes implementation requirements; a CPU simulation alone should not change NIST decisions.
- **data_and_inputs:** Round-3 reference code; paper fault traces/glitch parameters; STM32F405 board (not available); software emulator if used.
- **cpu_feasibility:** Fails the decisive-test requirement. Clock glitching, fault injection and validation are hardware experiments. CPU can only prepare hypotheses.
- **estimated_cpu_hours:** 0-20 for emulator setup; not decisive without hardware.
- **main_risks:** Simulation may miss physical fault propagation; reference implementation not deployment; countermeasures may be straightforward; NIST clock outside window.
- **falsification_tests:** Try to reproduce a recovered key on CPU emulator; failure does not refute hardware result. Hardware-independent refutation would require showing the published traces cannot arise from stated faults, which needs artifacts.
- **plausible_citing_communities:** Fault-injection hardware labs; secure-element/embedded implementers; NIST signature evaluation; masking/formal countermeasure researchers.
- **gate_status_guesses:** G0 fail/uncertain; G1 pass; G2 fail; G3 low for CPU-only; G4 pass.
- **kill_or_shelve_reason:** Shelve for this CPU-only mission. Revisit only if a hardware partner or a purely formal countermeasure question appears.
- **next_action:** No CPU experiment now. Track whether teams publish countermeasures or updated reference code.

---

## C1-13

- **candidate_id:** C1-13
- **domain:** Privacy-preserving credentials / BBS signatures / concrete q-SDH security
- **working_title:** Does BBS standardization need a unique-message signing profile to claim tight q-SDH security?
- **contested_question:** Given that tight reductions for BBS are known only when each message is signed at most once, should the CFRG/W3C deployment profile restrict repeated signatures on the same message or state a non-tight concrete bound for that case?
- **current_belief_or_dispute:** draft-irtf-cfrg-bbs-signatures-16 (2026-12-15) integrates CT25 and CHT26 in section 6.1. It says an attacker with N signatures needs roughly `2^(q/2)/N^(1/2)` time, and for BLS12-381 with N=2^30 this is roughly 110 bits; section 6.7 separately estimates curve discrete-log security around 117 bits. CHT26 proves a tight reduction when each message is signed at most once, including derandomized signing, but a meta-reduction says no algebraic reduction to q-SDH can be tight when multiple signatures on the same message are allowed. This tightness limitation is resolved in the literature, not an open attack. What remains is whether standards profiles need to encode the unique-message condition or whether the conservative concrete bound is sufficient.
- **named_deciding_body:** CFRG BBS editors/chairs and W3C VC-related profiles.
- **decision:** Publish the security text as sufficient, add a unique-message profile requirement, or specify a different concrete bound for repeated messages.
- **decision_date:** Draft -16 is active RG work dated 2026-12-15, expiring 2027-06-18; no RGLC date verified.
- **date_confidence:** Uncertain/no confirmed deadline.
- **decision_clock_primary_source:** {title: "The BBS Signature Scheme draft-irtf-cfrg-bbs-signatures-16 / Datatracker", url: "https://datatracker.ietf.org/api/v1/doc/document/draft-irtf-cfrg-bbs-signatures/?format=json", publication_date: "rev -16, 2026-12-15; expires 2027-06-18", relevant_evidence: "Active RG Document state, no last call/poll state."}
- **primary_sources_read:**
  - {citation: "draft-irtf-cfrg-bbs-signatures-16, sections 6.1 and 6.7", url: "https://www.ietf.org/archive/id/draft-irtf-cfrg-bbs-signatures-16.txt", date: "2026-12-15", what_it_establishes: "Concrete d-SDH estimate, 110 bits at N=2^30 for BLS12-381, 117-bit curve estimate, cites CT25 and CHT26."}
  - {citation: "Chairattana-Apirom, Hofheinz, Tessaro, Tight Security for BBS Signatures", url: "https://eprint.iacr.org/2025/1973", date: "received 2025-10-22; revised 2026-02-20; EUROCRYPT 2026 per draft", what_it_establishes: "Tight reduction for at-most-once-per-message signing; meta-reduction rules out algebraic tight q-SDH reduction for repeated same-message signatures."}
- **closest_existing_work:** CT25 concrete cryptanalysis, CHT26 tight/non-tight result, draft section 6.1. The standard has already incorporated the central paper, leaving only deployment-profile interpretation.
- **priority_and_novelty_assessment:** Low. Theory is settled and draft text is current. A profile audit is useful but unlikely to yield a decisive new research result.
- **proposed_new_result:** Classify real credential issuance patterns as unique-message or repeated-message, test toy bilinear-group instances for the concrete gap between tight and non-tight reductions, and state a maximum signatures-per-message budget for the 117/128-bit deployment target. Recommend profile language only if repeated signing is common.
- **decision_changed:** Evidence that major profiles repeat messages with large N might motivate a restriction; otherwise the existing 110-bit statement already resolves the concern.
- **data_and_inputs:** draft -16; CHT26; CT25; W3C profile issuance patterns; BLS12-381 scalar order and N.
- **cpu_feasibility:** Low for a decisive result. Arithmetic bound evaluation is trivial; toy pairing experiments do not prove deployment security, and real q-SDH attacks are infeasible.
- **estimated_cpu_hours:** 10-30 for an audit; not recommended.
- **main_risks:** Already addressed in draft; no active dispute; no hard clock; theoretical negative reduction is not an attack.
- **falsification_tests:** Show the draft omits the unique-message condition while a major profile repeats messages; show the conservative estimate understates a known attack; otherwise no gap.
- **plausible_citing_communities:** W3C credentials/digital identity; pairing-based cryptography; CFRG privacy standards; selective-disclosure wallet implementers.
- **gate_status_guesses:** G0 fail/uncertain; G1 fail/uncertain; G2 fail; G3 low; G4 pass.
- **kill_or_shelve_reason:** Shelve. Standards text already incorporates the relevant tightness result and states the conservative bound.
- **next_action:** No experiment now. Revisit only if a profile proposes repeated same-message signing at large N.

---

## C1-14

- **candidate_id:** C1-14
- **domain:** Password hashing / memory-hard functions / multi-instance security
- **working_title:** Does Argon2id inherit any proven multi-instance password unrecoverability bound?
- **contested_question:** Do graph-based password hashing bounds proved for data-independent Catena extend to Argon2id's data-dependent memory access, or is its multi-instance unrecoverability still formally open?
- **current_belief_or_dispute:** Dodd, Farshim, Shahandashti and Southern's 2026 paper gives the first formal treatment of unrecoverability for graph-based data-independent MHFs in the multi-instance setting, extends ex-post-facto pebbling and unrecoverability-to-unguessability reductions, and combines them with Catena graph lower bounds to obtain concrete bounds for Catena. The abstract does not claim a bound for Argon2id or other data-dependent MHFs; the usual per-evaluation CMC guarantees do not by themselves show that passwords in a compromised bank remain unrecoverable. Argon2id is specified in RFC 9106. Thus a proof gap is unresolved, but no new attack on Argon2id was found and no standards revision is scheduled.
- **named_deciding_body:** IRTF CFRG as maintainers of RFC 9106 and the password-hashing research community. No active revision or decision docket verified.
- **decision:** Revise RFC 9106 security guidance or accept that multi-instance unrecoverability for Argon2id remains a research assumption.
- **decision_date:** None found.
- **date_confidence:** No decision clock. Fails G0.
- **decision_clock_primary_source:** {title: "RFC 9106, Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications", url: "https://www.rfc-editor.org/rfc/rfc9106.html", publication_date: "September 2021; no revision docket found on 2026-12-20", relevant_evidence: "Published informational RFC; not a pending decision. The new ePrint 2026/018 does not announce an RFC update."}
- **primary_sources_read:**
  - {citation: "Dodd, Farshim, Shahandashti, Southern, Multi-Instance Unrecoverability of iMHF-Based Password Hashing", url: "https://eprint.iacr.org/2026/018", date: "received 2026-01-06; last revised 2026-11-30", what_it_establishes: "First formal multi-instance unrecoverability for graph-based data-independent MHFs; concrete bounds for Catena; no Argon2id bound in abstract."}
  - {citation: "RFC 9106, Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications", url: "https://www.rfc-editor.org/rfc/rfc9106.txt", date: "September 2021", what_it_establishes: "IRTF/CFRG informational standard for Argon2; no revision docket."}
- **closest_existing_work:** Alwen-Serbinenko ex-post-facto pebbling; Farshim-Tessaro unrecoverability reductions; Catena CMC lower bounds. This paper is the closest work and explicitly targets iMHFs.
- **priority_and_novelty_assessment:** Important conceptual gap but poor scouting fit. Extending to data-dependent Argon2id likely requires a new proof technique, not a weeks-scale CPU experiment.
- **proposed_new_result:** Extend ex-post-facto pebbling to Argon2id data-dependent addressing and prove a multi-instance bound under explicit random-oracle/ideal-cipher assumptions, or construct a toy data-dependent graph where the iMHF bound fails and measure password-recovery advantage exhaustively. A toy counterexample would not break RFC 9106 at production parameters.
- **decision_changed:** A rigorous bound strengthens RFC 9106 guidance; a separation motivates parameter or algorithm migration. Without a standard revision, impact is scholarly only.
- **data_and_inputs:** ePrint 2026/018; RFC 9106; Argon2id indexing graph; toy graphs; dictionary distributions; cumulative pebbling cost.
- **cpu_feasibility:** Weak. Toy exhaustive password recovery is CPU-feasible but may not generalize. The decisive result is a theorem, not computation.
- **estimated_cpu_hours:** 10-40 for toy work; theory may take weeks with uncertain success.
- **main_risks:** Open problem may be hard; no standards decision; toy counterexample irrelevant to real Argon2id; proof assumptions may not match deployment.
- **falsification_tests:** Try to instantiate iMHF proof steps on a small data-dependent graph; proof failure does not imply attack. A concrete multi-instance guessing advantage beyond generic bounds on toy Argon2id would refute the optimistic assumption.
- **plausible_citing_communities:** Password-hashing/memory-hard-function theorists; credential-breach defense practitioners; CFRG reviewers; password-bank compromise economics.
- **gate_status_guesses:** G0 fail; G1 pass (open proof gap, no attack); G2 fail/uncertain; G3 pass; G4 pass.
- **kill_or_shelve_reason:** Shelve. No pending standards decision and no CPU-feasible decisive production-relevant test within weeks.
- **next_action:** No experiment now. Assign only to a theory-heavy follow-up on data-dependent pebbling.
