# Scout 9, systems round 2: compilers, languages, runtimes, numerical computing, databases, hardware

Scouting date: 2026-12-20. Scope: CPU-only, 8-core Apple Silicon, 16 GB RAM, optionally a small x86-64 cloud instance within about $20. Sources were fetched during scouting unless labeled otherwise. This round favors candidates not already in `scout4_systems.md`; IEEE P3109 is retained only because its draft status moved after round 1 and it remains one of the strongest clocks.

## Gate rubric

Same guesses as scout 4: **G0** named decider plus primary-source clock for a decision by 2027-12-20; **G1** live, specific, unresolved or contested quantitative claim; **G2** decisive CPU-only test plausible in about 60 CPU-hours; **G3** material new result remains after authors' checks; **G4** at least three credible citing communities and manageable risk. Pass/fail/uncertain below are judgments, not facts.

## Top three

1. **C9-01, C++26 contracts and GCC's default conservative-IPA workaround.** Hard ballot clock, only one production compiler currently implements the feature, and a concrete untested delta: what does GCC 16's default-on `-fcontracts-conservative-ipa` cost on nonthrowing checks? **Strongest reason not 10/10:** the famous 47% JPEG XL number is a GCC-versus-Clang general IPA comparison, not a contracts-on/off measurement, and P4272R0 itself calls the defect unrelated to contracts design. A result may be classified as a GCC bug and not falsify the language-design claim. Also only GCC can be tested today.
2. **C9-04, JEP 545 ZGC startup/warmup headline.** Confirmed JDK 28 GA date, exact reported numbers, and a clean decomposition: the almost-40% startup win uses the slow pre-touched baseline, while the almost-90% warmup win uses the small-heap baseline. **Strongest reason not 10/10:** JEP 545 publishes every scenario and number, so this is a framing/Pareto claim rather than hidden contradictory data; the original 20 GB heap exceeds the local machine and the result may be specific to Spring PetClinic and Linux large pages.
3. **C9-03, JEP 401 value objects.** Confirmed JDK 28 GA, a sharp allocation counterexample from an Oracle C2 engineer, and a factorial experiment that can separate representation wins from erasure penalties. **Strongest reason not 10/10:** the regression is already publicly diagnosed with a source-level fix, JEP 401 expressly does not guarantee any optimization or layout, and JDK 28 shipping a preview does not adjudicate the performance claim.

**Close fourth:** C9-02 IEEE P3109. Standards leverage is excellent, but the encoding mismatch was already a round-1 candidate and the final D1 text is paywalled/unread here.

## Candidate summary

| ID | Working title | Named deciding body | Expected decision | Date confidence |
|---|---|---|---|---|
| C9-01 | C++26 contracts: is nonthrowing enforcement free under GCC 16? | ISO C++ national bodies, second DIS ballot | Approve/disapprove/disposition comments, about Feb 2027 | ballot start confirmed; close estimated |
| C9-02 | P3109 binary8 versus OCP MX E4M3 | IEEE P3109 WG, MSC/DSA-SC, IEEE SA ballot group | Approve/revise draft by PAR expiry | PAR deadline confirmed; ballot timing unverified |
| C9-03 | Valhalla value objects: guaranteed footprint win or context-dependent? | OpenJDK Lead/Area Leads, JDK 28 Release | Ship JEP 401 preview in JDK 28 | confirmed |
| C9-04 | ZGC adaptive heap: two headline gains from two different baselines | OpenJDK JDK 28 Release | Ship JEP 545 in JDK 28 | confirmed |
| C9-05 | Leyden AOT cache: startup gains under workload drift | OpenJDK JDK 28 Release | Ship JEP 544 in JDK 28 | confirmed |
| C9-06 | DuckDB 2.0 recursive CTE rewrite on selective frontiers | DuckDB maintainers | Add cost-based fallback or retain shared build | rolling, no SLA |
| C9-07 | ClickBench three-iteration hot metric and JVM warmup | ClickBench maintainers | Increase default hot iterations or keep methodology | rolling, no SLA |
| C9-08 | LLM-VeriOpt: checker approval versus execution correctness | LLM-VeriOpt authors/artifact maintainers; AICS-27 workshop | Correct gate defaults and reported loop claims | workshop dates confirmed; technical verdict absent |
| C9-09 | Pluto 0.13.1 miscompilations found by PolCert | Pluto maintainers | Confirm/fix 13 wrong-code cases | no public commitment |
| C9-10 | MaxSim CPU kernels: latency claims versus scoring contracts | maxsim-cpu, NumKong and sweet-search maintainers | Fix reported defects and qualify speed claims | no central SLA |
| C9-11 | Errpedia: exact vector search is not mathematically exact | Maintainers of 20 tested libraries/databases | Fix or document numerical failure modes | rolling, no central SLA |
| C9-12 | TC39 fused multiply-add: accuracy and hardware-speed claim | Ecma TC39 | Advance FMA proposal or request changes | meeting confirmed; vote not tabled |

---

## C9-01

- **candidate_id:** C9-01
- **domain:** compilers / C++ standards / code generation
- **working_title:** C++26 contracts: does nonthrowing enforcement really have zero binary and runtime cost under the only shipping implementation?
- **contested_question:** Enforcing C++26 contract assertions on trivially nonthrowing predicates imposes no unavoidable code-size or runtime cost, rather than exposing a broad default-on GCC interprocedural-optimization penalty.
- **current_belief_or_dispute:** P3846R1 says that for nonthrowing predicates "there is no cost in binary size or runtime overhead on any platform." P4272R0 disputes the adequacy of the responses and says 16 of 18 objections were not settled. Its 47% JPEG XL number is real but is Jan Hubicka's report about return-value propagation across COMDAT functions improving JPEG XL encoding versus Clang; P4272R0 itself says contracts exposed a compiler defect and "does not make the defect a contracts design issue." The distinct quantitative gap is GCC 16's default-on `-fcontracts-conservative-ipa` workaround. It prevents IPA when an inline body is visible because contract semantics may differ between TUs. No fetched source quantifies what that default costs on ordinary inline-heavy code with nonthrowing checks.
- **named_deciding_body:** ISO C++ national bodies voting in the second DIS ballot, with WG21/SC22 editors processing comments.
- **decision:** Approve C++26, disapprove again, or resolve the remaining comments before publication. The performance subclaim decides whether "zero cost" is a sound design premise or needs implementation qualifications.
- **decision_date:** Second DIS ballot starts later in December 2026; close expected about February 2027 (estimated; exact closing date not verified).
- **date_confidence:** ballot start confirmed; close estimated.
- **decision_clock_primary_source:** {"title":"N5071, Editors' Report: Programming Languages - C++","url":"https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/n5071.html","publication_date":"2026-12-15","relevant_evidence":"First C++26 DIS ballot ran July to October 2026 and was disapproved. WG21 created DIS Version 2 and says its ballot period starts later in December. Records P4451R2 being applied to Version 2."}
- **primary_sources_read:**
  - {"citation":"WG21 P3846R1, C++26 Contract Assertions, Reasserted","url":"https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p3846r1.pdf","date":"printed 2025-11-03","what_it_establishes":"Concern 11 claims no binary-size or runtime cost for the overwhelming majority of trivially nonthrowing predicates."}
  - {"citation":"WG21 P4272R0, Addressed but Unresolved","url":"https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4272r0.pdf","date":"2026-09-03","what_it_establishes":"Scorecard says 16 of 18 objections unsettled; Concern 4 quotes the 47% JPEG XL report and the dedicated GCC workaround, but classifies the underlying failure as a compiler defect."}
  - {"citation":"WG21 P4451R2, Early Adoption of an Always-Enforced Label","url":"https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2026/p4451r2.pdf","date":"2026-11-19","what_it_establishes":"Always-enforced label incorporated into DIS Version 2; relevant to enforcement and duplicate-check cost."}
  - {"citation":"GCC C++ dialect options, GCC 16.2.0","url":"https://gcc.gnu.org/onlinedocs/gcc-16.2.0/gcc/C_002b_002b-Dialect-Options.html","date":"accessed 2026-12-20","what_it_establishes":"`-fcontracts-conservative-ipa` prevents IPA from acting when an inline function body is visible, because contract evaluation conditions may differ between TUs."}
  - {"citation":"GCC commit cac7958, c++, contracts: work around PR121936 by wrapping terminate","url":"https://github.com/gcc-mirror/gcc/commit/cac7958","date":"committed 2025-10-31","what_it_establishes":"Adds no-IPA terminate wrapper and `flag_contracts_conservative_ipa`; option is initialized to 1, hence default on."}
  - {"citation":"GCC C++ standards support","url":"https://gcc.gnu.org/projects/cxx-status.html","date":"accessed 2026-12-20","what_it_establishes":"Contracts P2900R14 supported in GCC 16; P4451R2 listed for GCC 17. GCC homepage records 16.2 released 2026-08-07."}
  - {"citation":"Clang C++ status","url":"https://clang.llvm.org/cxx_status.html","date":"accessed 2026-12-20","what_it_establishes":"Lists Contracts P2900R14 as No. Local Apple Clang 21.0.0 also rejects `pre(...)` in C++26 mode and has no `-fcontracts` option. MSVC status not independently verified."}
- **closest_existing_work:** P3846R1 cost argument; P4272R0 settlement audit; GCC PR121936 and Hubicka's vector/JPEG XL comments; commit cac7958; compiler support tables.
- **priority_and_novelty_assessment:** Highest decision urgency. Rerunning the 47% comparison is not novel and would be misinterpreted as contract overhead. Novel result: a compiler/code-generation decomposition that measures GCC's conservative-IPA tax with nonthrowing predicates only, toggles the workaround independently, and separates assertion evaluation from lost IPA. This tests a mechanism the papers identify but do not quantify.
- **proposed_new_result:** Factorial GCC 16.2 x86-64 matrix varying contracts present/absent, ignore/observe/enforce, throwing/nonthrowing predicate, inline/noninline, conservative IPA on/off, and optimization level. Use minimal vector growth and inline-heavy kernels, inspect assembly and object sizes, and time with pinned CPU and confidence intervals. Optionally build the paper's reduced `std::vector<pair<uint32_t,uint32_t>>` case and an x86 JPEG XL build only after the minimal result. Report which deltas disappear when the workaround is off.
- **decision_changed:** If nonthrowing enforcement is identical once the GCC workaround is removed, zero-cost is supported but GCC needs an implementation note. If the default workaround imposes material overhead on ordinary inline code, P3846's universal wording needs qualification and national bodies have a concrete implementation defect to weigh.
- **data_and_inputs:** P2900/P3846/P4272/P4451; GCC 16.2 on x86-64 Linux; optionally GCC 17 snapshot and Clang 22 for comparison; GCC PR121936 reduced vector loop; pinned JPEG XL source if pursuing the secondary reproduction. The exact contract-enabled JPEG XL configuration behind the 47% is not given because that number predates contracts.
- **cpu_feasibility:** High. Compilers, small benchmarks and assembly inspection fit local CPU or a short x86 cloud run. JPEG XL full encode benchmarks are optional and should not dominate the decisive test. No GPU.
- **estimated_cpu_hours:** 12-30 for compiler matrix and repeats; 15-40 more only if building and ablating JPEG XL on x86.
- **main_risks:** Only GCC implements the feature, so cross-compiler generality is unavailable. GCC 16.2 and 17 snapshots differ. Contracts syntax and semantics remain ballot-moving. Microbenchmarks can overfit. Thermal noise on one laptop. The 47% figure may not reproduce with GCC 16.2 and is not a contracts delta.
- **falsification_tests:** Find identical code, object size and repeated runtime for enforce versus unchecked nonthrowing predicates at every optimization level with the workaround on; or show any overhead vanishes with `-fno-contracts-conservative-ipa`. Conversely find a persistent slowdown in a minimal program with no throwing path and no changed IPA decision.
- **plausible_citing_communities:** C++ standards and national bodies; GCC/Clang implementers; performance and systems engineering; JPEG XL and image-codec developers; program-verification and safety communities.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: pass, G4: pass}
- **strongest_reason_not_10:** The headline anecdote is not a contracts-cost measurement and the observed penalty is an implementation workaround, so a positive result can be dismissed as a GCC bug rather than a flaw in C++26 contracts.
- **kill_or_shelve_reason:** Shelve JPEG XL reproduction after a bounded attempt if the old 47% comparison cannot be reconstructed. The minimal GCC workaround audit remains useful.
- **next_action:** Provision GCC 16.2 on x86-64, verify that the option defaults on, compile one nonthrowing enforce-versus-macro pair at O2/O3 with and without the workaround, and compare assembly before building a suite.

---

## C9-02

- **candidate_id:** C9-02
- **domain:** numerical formats / hardware arithmetic / IEEE standards
- **working_title:** IEEE P3109 binary8 versus OCP MX E4M3: interchangeable codes or different numbers?
- **contested_question:** P3109 binary8 and deployed OCP MX E4M3 codes are not interchangeable, so literal reinterpretation changes a material set of values and measurable quantization or dot-product results.
- **current_belief_or_dispute:** P3109 Interim Report v4.0 uses a single NaN, no negative zero and signed bias B=2^(K-P-1); its Binary8p4se examples put 2.0 at 0x48 and +infinity at 0x7F. OCP MX v1.0 E4M3 uses bias 7 and reserved NaN encodings with different signed-zero/special-value behavior. The working group approved its draft in 2026 and moved toward coordination and IEEE approval. The final D1 text is paywalled and was not read, so exact final encoding changes remain unverified.
- **named_deciding_body:** IEEE P3109 Working Group, IEEE Computer Society Microprocessor Standards Committee, CASS/DSA-SC, and the IEEE SA balloting group.
- **decision:** Approve or revise P3109 arithmetic formats and any normative interoperability guidance relative to deployed OCP formats.
- **decision_date:** Outer PAR expiry 2027-12-31; actual ballot start and approval date unverified.
- **date_confidence:** outer deadline confirmed; ballot timing unverified.
- **decision_clock_primary_source:** {"title":"IEEE-SA NESCom minutes, 18 June 2025","url":"https://standards.ieee.org/wp-content/uploads/2025/07/nescom-06182025min.pdf","publication_date":"2025-06-18","relevant_evidence":"Approves extension of the P3109 PAR to 2027-12-31. This is a confirmed outer deadline, not a ballot date."}
- **primary_sources_read:**
  - {"citation":"IEEE SA P3109 project page","url":"https://standards.ieee.org/ieee/3109/11165/","date":"accessed 2026-12-20; PAR approved 2023-02-15","what_it_establishes":"Active PAR for draft arithmetic formats for machine learning; draft is available to purchase. IEEE Xplore listing for P3109/D1 dated June 29 2026 appeared in search results but was not readable here, so final contents are unverified."}
  - {"citation":"IEEE P3109 Working Group Interim Report v4.0","url":"https://docenti.ing.unipi.it/m.cococcioni/IEEE_P3109_WG_Interim_Report_ver_4.0_2026_06_26.pdf","date":"2026-06-26","what_it_establishes":"Unapproved draft formulas, bias and Binary8p4se anchor values."}
  - {"citation":"OCP Microscaling Formats (MX) Specification v1.0","url":"https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf","date":"v1.0; publication date unverified","what_it_establishes":"Deployed MX E4M3 bias and NaN/special-value rules."}
  - {"citation":"IEEE MSC meeting minutes for 2026-07-14, approved 2026-10-13","url":"https://sagroups.ieee.org/msc/wp-content/uploads/sites/387/2026/10/20260714-MSC-Meeting-Minutes_Approved.pdf","date":"meeting 2026-07-14; approval 2026-10-13","what_it_establishes":"P3109 WG had approved its draft and was completing corrections before mandatory coordination; MSC approval had not yet occurred."}
- **closest_existing_work:** P3109 interim tables and examples; OCP MX v1.0 tables; format conversion implementations and crosswalk tables in numerical libraries.
- **priority_and_novelty_assessment:** High standards leverage but reduced novelty because round 1 already proposed the exhaustive encoding ledger. New value now is tying the ledger to the D1 ballot and measuring consequence: which codes are affected and whether wrong crosswalks change dot products on realistic low-precision tensors. This is partly a repeat with an updated clock.
- **proposed_new_result:** Independently implement both decode maps from written formulas; exhaust all 256 codes; classify sign, exponent, significand, zero, subnormal, infinity and NaN; publish a mismatch count and directed value errors. Run deterministic quantized matrix products with correct conversion versus raw reinterpretation and report error tails and classification flips.
- **decision_changed:** A large systematic value error supports prominent non-equivalence text in P3109 and conversion conformance tests. If errors are confined to rare codes, a footnote suffices.
- **data_and_inputs:** P3109 Interim Report v4.0; D1 if obtainable; OCP MX v1.0; synthetic tensors spanning normal, subnormal, near-overflow, signed zero and NaN; optional existing FP8 kernels for independent check.
- **cpu_feasibility:** Very high. Exhaustive 256-code tables and small NumPy/C matrix products are trivial on CPU; effort is specification reading and independent implementation.
- **estimated_cpu_hours:** 8-25.
- **main_risks:** D1 may differ from the interim report; paywall blocks exact verification. Bias/special-case misreading would invalidate results. MX block scales must not be conflated with scalar encoding. Round-1 overlap lowers novelty.
- **falsification_tests:** Obtain D1 or newer ballot text showing the selected encoding now matches OCP on all finite and special codes; or find that intended interchange requires value conversion, making raw-bit mismatch irrelevant by definition.
- **plausible_citing_communities:** IEEE floating-point and numerical-analysis communities; AI accelerator and kernel engineers; quantized-model evaluation; ML framework and compiler developers.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** Already scouted in round 1, and the final ballot draft is unread; a mismatch ledger may merely restate encoding tables both standards communities already know.
- **kill_or_shelve_reason:** Shelve if D1 adopts OCP-compatible codes or if the ballot text cannot be obtained before effort expands. Do not rely on interim values as final.
- **next_action:** Try to obtain D1 through IEEE or WG contacts. In parallel transcribe interim and OCP formulas independently and verify the two anchor values before enumerating all codes.

---

## C9-03

- **candidate_id:** C9-03
- **domain:** language runtimes / JVM / value types / performance
- **working_title:** Valhalla value objects: guaranteed allocation and locality win, or context-dependent regression?
- **contested_question:** Converting immutable Java records to value classes reliably reduces allocation and improves performance, rather than creating megamorphic interface materialization penalties such as 192 bytes allocated per call.
- **current_belief_or_dispute:** JEP 401 says value objects give JVMs freedom to improve footprint, locality and GC and that suitable JDK classes will migrate. It explicitly does not guarantee an optimization or memory layout. Oracle C2 engineer Johan Sjolen's 2026-08-21 investigation shows both directions: a final flattened `FourLongs` inside a value `Envelope` occupies 33 bytes instead of a reference, and scalar replacement eliminates allocation in a monomorphic loop. But a user's parser slowed after records became value records. In the reduced reproducer, type erasure forces calls through `Object apply(Object)` at megamorphic sites; C2 materializes scalar values, allocating 192 bytes per `reproduce` invocation. Explicitly redeclaring the typed method reduced allocation to zero. The general incidence and size of this penalty are unresolved.
- **named_deciding_body:** OpenJDK Lead and Area Leads via JEP process; JDK 28 Release Team for delivery. C2 team owns the compiler investigation.
- **decision:** Deliver JEP 401 as a preview in JDK 28 and decide what performance guidance or compiler work accompanies it. Finalization would be a later JDK decision.
- **decision_date:** JDK 28 General Availability 2027-03-09; Rampdown One began 2026-12-03 and feature set is frozen.
- **date_confidence:** confirmed schedule; technical verdict timing estimated.
- **decision_clock_primary_source:** {"title":"JDK 28 project page","url":"https://openjdk.org/projects/jdk/28/","publication_date":"last updated 2026-12-03","relevant_evidence":"JDK 28 is in Rampdown Phase One, feature set frozen, GA 2027-03-09. JEP 401 Value Objects (Preview) is in its feature list."}
- **primary_sources_read:**
  - {"citation":"JEP 401: Value Objects (Preview)","url":"https://openjdk.org/jeps/401","date":"created 2020-08-13; updated 2026-12-18","what_it_establishes":"Status Integrated, Release 28. Goals claim freedom to improve footprint/locality/GC; non-goals say no guarantee of any particular optimization strategy or layout."}
  - {"citation":"Johan Sjolen, Compiler Sympathy: How the JVM Treats Value Classes","url":"https://johan-sjolen.github.io/post/compiler-sympathy/compiler-sympathy/","date":"2026-08-21","what_it_establishes":"Flattened layout example; scalarization win; erased megamorphic interface reproducer allocates 192 bytes per invocation, reduced to zero by typed redeclaration; C2 team investigating."}
- **closest_existing_work:** JEP 401 and JEP 539; Valhalla early-access builds; Sjolen's field-layout and allocation analysis; valhalla-dev user report; existing JMH allocation profiling.
- **priority_and_novelty_assessment:** Strong timing and a concrete mechanism. The single regression is already public and diagnosed, so reproducing it alone is weak. Novel result: incidence map across generic arity, interface polymorphism, final versus mutable fields, arrays versus fields, and value versus identity records; determine how often semantic benefits outweigh materialization and whether source-level typed overloads or compiler changes remove the loss.
- **proposed_new_result:** Build a pinned JDK 28 early-access factorial benchmark, verify layouts with field-layout diagnostics and generated code, measure allocated bytes per operation and throughput. Include monomorphic, bimorphic and megamorphic calls; erased and explicitly typed bridges; small and large records; final and mutable holders; array storage. Publish a decision table showing when value conversion wins or loses and whether a source fix restores zero allocation.
- **decision_changed:** If losses are confined to avoidable erased megamorphic patterns and typed redeclaration fixes them, preview can ship with guidance. If common generic abstractions routinely erase scalarization, performance guidance and C2 work should precede promotion from preview.
- **data_and_inputs:** JDK 28 early-access arm64 build; JEP 401 syntax; Sjolen reproducer; synthetic parsing workloads; JMH or JFR allocation profiling; optional x86 cloud cross-check.
- **cpu_feasibility:** High on Apple Silicon; blog includes AArch64 assembly. Small benchmarks, JFR/JMH and compilation logs fit easily. Avoid unreliable wall-clock claims from microbenchmarks without forks and warmup.
- **estimated_cpu_hours:** 10-25.
- **main_risks:** Preview syntax/build changes; diagnostic flags may need experimental unlock; C2 may change before GA; allocation measurement can perturb optimization; benchmark overfit. The public blog already supplies the main counterexample.
- **falsification_tests:** Show the 192-byte allocation disappears on current build, or find no throughput difference across a broad set of realistic parsers where value conversion changes no semantics. Conversely find persistent materialization with typed redeclaration and no escape.
- **plausible_citing_communities:** JVM compiler and runtime engineers; Java performance/Valhalla communities; language designers implementing value types; profiler and allocation-analysis researchers.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** The counterexample is already diagnosed publicly and JEP 401 explicitly declines to promise optimization, so a regression cannot refute the specification and the shipping decision is already feature-frozen.
- **kill_or_shelve_reason:** Shelve the broad suite if the local JDK 28 build differs materially from the blog build or C2 already removes the allocation; a small guidance note would not justify 60 hours.
- **next_action:** Download the pinned JDK 28 EA arm64 build, compile the blog reproducer and `FourLongs` layout example, confirm 192 bytes versus zero, then freeze benchmark dimensions.

---

## C9-04

- **candidate_id:** C9-04
- **domain:** JVM runtime / garbage collection / performance measurement
- **working_title:** ZGC adaptive heap: do the almost-40% startup and almost-90% warmup gains survive baseline reconciliation?
- **contested_question:** JEP 545's adaptive ZGC eliminates the startup-versus-warmup tradeoff and removes the need for `-Xms`, `-Xmx` or pre-touch tuning, rather than merely matching the good axis of each tuned baseline.
- **current_belief_or_dispute:** JEP 545 reports Spring PetClinic on a 32 GB machine. Scenario 1, JDK 25 ZGC with `-Xms2M -Xmx20G`, starts in 5.86 s but warms up around 80 s. Scenario 2, JDK 25 ZGC with `-Xms20G -Xmx20G -XX:+AlwaysPreTouch`, starts in 9.45 s but warms up in 10 s. Scenario 3, JDK NN with adaptive sizing, starts in 5.84 s and warms up in 10 s. The summary says startup falls almost 40% and warmup almost 90%. Those percentages use different baselines: 5.84 versus 9.45 is about 38% lower startup, and 10 versus 80 is 87.5% lower warmup. Against the small-heap baseline, startup is essentially unchanged; against the pretouched large-heap baseline, warmup is unchanged. The real result is a Pareto improvement that avoids choosing between tuned extremes, not a win on both axes over either. The JEP reports the scenarios transparently, so the dispute is interpretation and generality.
- **named_deciding_body:** OpenJDK Lead/Area Leads and JDK 28 Release Team; ZGC maintainers.
- **decision:** Ship JEP 545 in JDK 28 and establish default ZGC guidance that manual initial/max heap and pre-touch are no longer desirable.
- **decision_date:** JDK 28 GA 2027-03-09.
- **date_confidence:** confirmed.
- **decision_clock_primary_source:** {"title":"JDK 28 project page","url":"https://openjdk.org/projects/jdk/28/","publication_date":"last updated 2026-12-03","relevant_evidence":"Feature frozen in Rampdown One; lists JEP 545 Faster Startup and Warmup with ZGC; GA 2027-03-09."}
- **primary_sources_read:**
  - {"citation":"JEP 545: Faster Startup and Warmup with ZGC","url":"https://openjdk.org/jeps/545","date":"fetched 2026-12-20","what_it_establishes":"Scenario 1/2/3 timings above; claims almost 40% startup and almost 90% warmup reduction; says manual Xms/Xmx/AlwaysPreTouch should become neither necessary nor desirable."}
  - {"citation":"JDK 28 project page","url":"https://openjdk.org/projects/jdk/28/","date":"2026-12-03","what_it_establishes":"JEP 545 targeted and integrated for Release 28; GA clock."}
- **closest_existing_work:** JEP 545 case study; JEP 546 adaptive heap sizing; ZGC generational and large-page work; existing vendor GC tuning guidance.
- **priority_and_novelty_assessment:** Excellent clock and an unusually clean quantitative framing issue. Novel result: independent Pareto replication and sensitivity analysis. Test whether adaptive mode still matches tuned extremes when heap size, machine RAM, request rate, application footprint, macOS/Linux memory APIs, and GC choice vary. Also test whether 38% is mostly avoided pre-touch cost rather than faster adaptive expansion.
- **proposed_new_result:** Run Spring PetClinic or a pinned reproducible server on JDK 25 and JDK 28 EA across the three configurations plus adaptive with/without large pages and pre-touch, repeated cold runs. Measure time to first response, P99 latency, time until sustained below 20 ms, peak RSS and CPU. Scale heap/RAM for 16 GB and add a 32 GB x86 cloud run only if needed. Deliver Pareto plots and a baseline-reconciliation table.
- **decision_changed:** Confirming adaptive matches both best tuned axes strengthens default guidance. If adaptive loses materially on one axis once heap is sized to machine or on macOS, the claim needs platform/heap qualifications and manual tuning remains useful.
- **data_and_inputs:** JDK 25 and JDK 28 EA; JEP's PetClinic and custom load generator or equivalent pinned open-source load tool; 32 GB for exact configuration, smaller scaled configurations locally; no GPU.
- **cpu_feasibility:** CPU-only, but exact 20 GB heap needs a larger host than 16 GB. Local arm64 can run scaled configs and macOS behavior; a short 32 GB x86 cloud run may fit budget. Load generation is CPU-intensive and must not share cores with JVM.
- **estimated_cpu_hours:** 20-45 for builds, repeated runs and ablations; exact-cloud wall time likely under a few hours.
- **main_risks:** Single vendor application; noisy startup/P99; load generator bottleneck; 20 GB baseline not local; macOS lacks the Linux large-page path; JDK NN behavior may change before GA. Percentages already fully disclosed by JEP.
- **falsification_tests:** Find an adaptive configuration on local 16 GB or x86 that loses more than 10% on startup or warmup versus the better tuned baseline at equal peak RSS; or reproduce the exact JEP numbers, showing a pure Pareto improvement.
- **plausible_citing_communities:** JVM/GC engineers; performance and capacity-tuning practitioners; cloud runtime and startup researchers; systems measurement methodology communities.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: pass, G4: pass}
- **strongest_reason_not_10:** The JEP already publishes every scenario, so the critique is partly headline framing; independent replication on one app may not generalize and exact 20 GB runs exceed local RAM.
- **kill_or_shelve_reason:** Shelve if scaled local runs cannot reproduce the tradeoff direction or if JEP 546 interactions make configurations incomparable. Do not spend budget on exact cloud run until local direction is clear.
- **next_action:** Download JDK 25 and 28 EA arm64, locate pinned PetClinic/load scripts, run a small-heap versus adaptive cold-start smoke test with RSS and P99 logging.

---

## C9-05

- **candidate_id:** C9-05
- **domain:** JVM runtime / ahead-of-time compilation / startup and warmup
- **working_title:** Leyden AOT cache: do 65-80% startup gains survive workload drift and production mismatch?
- **contested_question:** JEP 544's AOT cache delivers substantial startup and warmup gains in production broadly enough to justify training-run workflows, rather than mainly when production closely matches the training run and CPU/GC configuration.
- **current_belief_or_dispute:** JEP 544 reports on a two-core Linux/x64 system that the AOT cache reduces startup of five framework applications by about 50-70% without AOT code and 65-80% with AOT code. In a javac workload compiling 50 files twenty times, cache without code improves startup about 30%, AOT code adds about 45% for total about 75%, and iteration time is close to steady state by the fourth iteration. The JEP also states training and production must be essentially similar, CPU architecture and features must match, and GC must match; otherwise AOT code is not loaded and only profile/class data remains. AOT and JIT code can differ because of class initialization order and run-varying static finals. The magnitude and likelihood of degradation under realistic drift are not quantified in the fetched text.
- **named_deciding_body:** OpenJDK Lead/Area Leads and JDK 28 Release Team; HotSpot compiler/runtime team.
- **decision:** Deliver JEP 544 in JDK 28 and recommend training-run AOT caches as a general startup/warmup optimization.
- **decision_date:** JDK 28 GA 2027-03-09.
- **date_confidence:** confirmed.
- **decision_clock_primary_source:** {"title":"JDK 28 project page","url":"https://openjdk.org/projects/jdk/28/","publication_date":"last updated 2026-12-03","relevant_evidence":"JEP 544 Ahead-of-Time Code Compilation is targeted to frozen JDK 28 feature set; GA 2027-03-09."}
- **primary_sources_read:**
  - {"citation":"JEP 544: Ahead-of-Time Code Compilation","url":"https://openjdk.org/jeps/544","date":"fetched 2026-12-20","what_it_establishes":"Startup percentages, javac warmup result, AOT/JIT differences and matching constraints; fallback to interpreter/JIT when code cannot load."}
  - {"citation":"JDK 28 project page","url":"https://openjdk.org/projects/jdk/28/","date":"2026-12-03","what_it_establishes":"JEP 544 integrated for Release 28; confirmed GA."}
- **closest_existing_work:** JEP 483/514/515 and Leyden earlier caches; JEP 544 benchmarks and linked source instructions; JVM CDS/AOT startup literature.
- **priority_and_novelty_assessment:** Strong confirmed clock and vendor quantitative claims. Novel result: robustness matrix under controlled drift, not another best-case startup rerun. Determine whether a cache trained on one workload helps, is neutral, or harms startup/warmup on neighboring workloads; compare AOT-only cache versus cache with profile data versus normal JIT; test GC mismatch and arm64 versus x64.
- **proposed_new_result:** Pin JDK 28 EA, train on workload A, run A and held-out workloads B/C on same CPU/GC. Measure process startup, time to first request, peak RSS, AOT cache size, time to steady throughput, and fallback logs. Include same-workload control, GC switched G1/ZGC, and CPU-feature mismatch where feasible. Report which gains are portable and when JIT replaces AOT code.
- **decision_changed:** If gains persist across modest workload changes and cache memory is reasonable, adoption guidance strengthens. If gains vanish or regress under drift, AOT caches should be recommended only for stable services with retraining and monitoring.
- **data_and_inputs:** JDK 28 EA on arm64 and optional x86 cloud; small open-source Java framework services or javac harness; recorded training workloads and held-out variants; `-XX:AOTCache`, PrintCompilation and related diagnostics.
- **cpu_feasibility:** High locally for javac and small services. Official five-framework two-core x64 study can be approximated in cloud cheaply; arm64 local provides cross-platform robustness. CPU-only, modest memory.
- **estimated_cpu_hours:** 15-35.
- **main_risks:** Early-access behavior changes; framework setup/network dependencies; training contamination if held-out workloads share classes; JVM startup variance; official benchmark scripts may be heavy. AOT is explicitly complementary to JIT, so steady-state parity is expected.
- **falsification_tests:** Show 65-80% startup reduction persists across materially different production workloads with same GC/CPU and no cache inflation; or find a realistic neighboring workload where AOT-enabled warmup is slower than plain JIT until replacement.
- **plausible_citing_communities:** JVM and AOT/JIT compiler engineers; cloud-native Java and serverless runtime communities; startup/warmup performance researchers; software deployment and observability practitioners.
- **gate_status_guesses:** {G0: pass, G1: pass, G2: pass, G3: pass, G4: pass}
- **strongest_reason_not_10:** Vendor-run benchmarks on two-core x64 and one javac micro-workload; matching constraints and fallback are already documented, and independent replication may confirm only what JEP claims rather than uncover a new defect.
- **kill_or_shelve_reason:** Shelve if JDK 28 EA cache creation is unreliable on macOS arm64 or if reproducing training requires unavailable proprietary frameworks. Use javac-only pilot before building larger services.
- **next_action:** Download JDK 28 EA, create a javac training run and AOT cache, verify cache use with PrintCompilation, and compare cold iterations with plain JIT.

---

## C9-06

- **candidate_id:** C9-06
- **domain:** databases / query execution / recursive queries
- **working_title:** DuckDB 2.0 recursive CTE rewrite: 42.6x broad traversal win versus 81x selective-frontier regression
- **contested_question:** DuckDB 2.0's retained recursive-CTE execution state is a broad performance improvement, rather than a regime-dependent bet that can make selective recursive queries up to about 81x slower.
- **current_belief_or_dispute:** DuckDB's 2026-08-25 engineering blog says recursive CTE execution now retains eligible epoch-invariant state and reports median reachability runtime falling from 4.051 s on 1.5.5 to 0.095 s on 2.0 preview, a 42.6x speedup. Issue 27436, opened 2026-10-18 and labeled reproduced, reports the opposite direction for a five-step walk over a sorted 50M-row edge table: 1.5.6 takes 0.016 s and 2.0 preview takes 1.293 s. At 1M, 10M and 50M rows the old times are 0.010, 0.012, 0.016 s and new times 0.055, 0.200, 1.293 s. EXPLAIN ANALYZE shows dynamic filters gone and a full scan on 2.0. Reporter attributes it to the recursion-independent hash-build retention rewrite #22211. Both can be true: one workload reaches much of the table, the other has a tiny frontier. The crossover and default policy are unresolved.
- **named_deciding_body:** DuckDB maintainers, specifically recursive CTE optimizer/execution authors; GitHub issue 27436 is the public record.
- **decision:** Add a cardinality/cost-based choice between retained shared hash build and old dynamic-filter plan, or accept the regression as the new tradeoff. Whether a stable release blocks on it is not public.
- **decision_date:** Rolling, no published SLA. 2.0 shipped 2026-10-21, 2.0.1 on 2026-11-20; issue was still open and reproduced when accessed 2026-12-20. Expected triage by 2027-06-30 is estimated only.
- **date_confidence:** estimated, no confirmed fix date.
- **decision_clock_primary_source:** {"title":"DuckDB issue 27436: performance regression from 1.5.6 to 2.0 in recursive CTE joined to large table","url":"https://github.com/duckdb/duckdb/issues/27436","publication_date":"2026-10-18","relevant_evidence":"Open, reproduced label; includes scaling table, SQL reproducer and EXPLAIN mechanism. This confirms a live dispute, not a dated upstream decision."}
- **primary_sources_read:**
  - {"citation":"How DuckDB Runs Recursive CTEs Faster","url":"https://duckdb.org/2026/08/25/how-duckdb-runs-recursive-ctes-faster.html","date":"2026-08-25","what_it_establishes":"42.6x median speedup on broad reachability example; retained hash builds and inline/scheduled selection."}
  - {"citation":"DuckDB issue 27436","url":"https://github.com/duckdb/duckdb/issues/27436","date":"opened 2026-10-18","what_it_establishes":"Reproduced regression table, real Wikidata subclass example, lost dynamic filters, suspected relation to #22211."}
  - {"citation":"DuckDB 2.0 and 2.0.1 release announcements","url":"https://duckdb.org/2026/10/21/announcing-duckdb-200.html","date":"2026-10-21; 2.0.1 announcement 2026-11-20","what_it_establishes":"Stable releases against which regression matters; second URL https://duckdb.org/2026/11/20/announcing-duckdb-201.html."}
- **closest_existing_work:** DuckDB blog, PR/rewrite #22211, issue 27436, possible related #27072; prior recursive CTE semi-naive evaluation and dynamic-filter literature.
- **priority_and_novelty_assessment:** Excellent reproducibility and a real shipped regression. The reporter already identified cause, so rediscovery is not novel. Novel result: map the crossover across frontier size, table size, sortedness, uniqueness, memory, thread count and plan shape; test whether a simple cardinality threshold recovers both workloads without per-query hints. This produces an actionable planner policy rather than another bug report.
- **proposed_new_result:** Pin DuckDB 1.5.6, 2.0.1 and nightly. Reproduce issue on Apple Silicon, vary frontier reach from 1 to millions, rows from 1M to50M, and key selectivity. Record plan, dynamic filters, rows scanned, buffer reads and median/P95 latency. Evaluate a planner rule using estimated frontier or join selectivity to select retained build versus per-iteration dynamic-filter plan; report oracle gap and regressions.
- **decision_changed:** If a cheap estimate separates regimes and recovers both, maintainers get a concrete fix design. If no available estimate predicts it, documenting a tuning knob may be the best outcome.
- **data_and_inputs:** Python duckdb packages for 1.5.6 and 2.0.1 or nightly, synthetic SQL from issue, optionally Wikidata-like sorted table; EXPLAIN ANALYZE and OS resource counters.
- **cpu_feasibility:** High on 16 GB for synthetic 50M-row two-integer table; memory roughly under a few GB. Runs are seconds, allowing many repeats. Avoid parallel heavy jobs.
- **estimated_cpu_hours:** 8-20.
- **main_risks:** Nightly may fix it mid-scouting; upstream labels and versions move; hardware/allocator differences; benchmark mostly single-query short times need many repeats; crossover estimate may need optimizer statistics not exposed.
- **falsification_tests:** Show issue does not reproduce on 2.0.1 arm64 with pinned SQL; or show one plan policy is never materially worse across both broad and selective frontiers.
- **plausible_citing_communities:** Database query-processing and optimizer researchers; DuckDB users doing graph/recursive analytics; analytics engineering and benchmark communities; semi-naive evaluation/Datalog researchers.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: pass, G3: pass, G4: pass}
- **strongest_reason_not_10:** No dated upstream decision or release SLA, and both the regression and likely cause are already public; only the crossover/policy extension is novel.
- **kill_or_shelve_reason:** Shelve if issue closes with a fix before experiments or if local 2.0.1 cannot reproduce. A single-platform confirmation without policy analysis is not enough.
- **next_action:** Install pinned 2.0.1 in an isolated environment, run the exact issue SQL at 1M/10M/50M rows and inspect EXPLAIN before building the sweep.

---

## C9-07

- **candidate_id:** C9-07
- **domain:** databases / benchmark methodology / JVM performance
- **working_title:** ClickBench's three-iteration hot metric measures JVM warmup noise, not steady-state engine speed
- **contested_question:** ClickBench's `min(iter2,iter3)` hot timing is a valid comparative measure for JVM-based engines, rather than a systematically pessimistic estimate distorted by JIT compilation and deoptimization.
- **current_belief_or_dispute:** Issue 934, opened 2026-05-19, argues two hot iterations cannot reach JVM steady state. On a 192-vCPU box, one JVM engine's 43-query suite-sum is reported as 4.88 s under current protocol, 4.07 s with three hot iterations, 3.61 s with four, 3.48 s with five, 3.41 s with six, and 3.30 s at nine. Current protocol is reported 48% above steady state, with only 5 of43 queries within10%; nine hot iterations puts43/43 within10%. Individual trajectories show iteration3 at1.5s versus steady42ms because a JIT recompile lands inside the timing. The reporter says the pattern reproduces on HotSpot C2 and GraalVM CE25 and affects many JVM engines, but measured magnitude is from one unnamed engine. Maintainer response and any decision are not verified here. This is a different issue from round-1 candidate C4-07, which concerned `concurrent_qps` and swap.
- **named_deciding_body:** ClickBench maintainers.
- **decision:** Increase default hot iterations above the current two, change aggregation, or retain methodology with JVM caveats.
- **decision_date:** Rolling, no published SLA; issue updated 2026-10-06 and still open on access. Expected by 2027-06-30 estimated only.
- **date_confidence:** estimated, no confirmed decision.
- **decision_clock_primary_source:** {"title":"ClickBench issue 934: methodology, 3 hot iterations is insufficient for JVM-based engines","url":"https://github.com/ClickHouse/ClickBench/issues/934","publication_date":"2026-05-19","relevant_evidence":"Open issue with quantitative warmup curves and methodology-change proposal. Confirms live dispute, not a dated maintainer decision."}
- **primary_sources_read:**
  - {"citation":"ClickBench issue 934","url":"https://github.com/ClickHouse/ClickBench/issues/934","date":"opened 2026-05-19; updated 2026-10-06","what_it_establishes":"Reported 48% suite-sum gap, per-iteration convergence table, JIT/deopt mechanism, proposal to raise default hot count."}
  - {"citation":"ClickBench repository methodology, Caching section","url":"https://github.com/ClickHouse/ClickBench#caching","date":"accessed via issue description 2026-12-20","what_it_establishes":"Current protocol runs each query three times and reports min(iter2,iter3) as hot, according to issue; repository itself not line-audited here."}
- **closest_existing_work:** ClickBench methodology README; issue 934; prior JVM benchmark warmup literature; round-1 ClickBench issue 946 on `concurrent_qps`.
- **priority_and_novelty_assessment:** Strong measurement-science question with direct published leaderboard implications. Novelty is moderate because reporter supplies a full convergence table. New result could be engine-independent: test several JVM engines under identical warmup budgets, model which JIT tier transitions occur at which iteration, and propose a statistically defensible stopping rule with confidence intervals rather than fixed count.
- **proposed_new_result:** Pin two or more JVM engines, a smaller official-format dataset that fits16GB, and run 15-20 hot iterations on local8 cores. Compare min-of-two, median, trimmed mean and first-iteration-below-threshold. Record JIT compilation/deoptimization logs and query-by-query convergence. Separately audit whether leaderboard ordering changes between min-of-two and steady state. Explicitly report that absolute 192-vCPU magnitudes may not transfer.
- **decision_changed:** If ranking reversals persist across engines and repeated local runs, fixed-three methodology is indefensible for JVM engines. If only absolute times inflate while ranks hold, caveat emptor may suffice.
- **data_and_inputs:** ClickBench JVM engine or engines supporting local macOS/Linux arm64, e.g. a Java-based SQL engine documented by project; pinned benchmark subset; JIT unified logging; scripts for repeated cold processes.
- **cpu_feasibility:** Uncertain. Official full suite was measured on192vCPUs and multiple engines on16GB may be painful. A directional two-engine local study is plausible, but reproducing published absolute numbers likely exceeds60 CPU-hours and RAM. This is the weakest compute-fit candidate.
- **estimated_cpu_hours:** 20-60 for a reduced directional study; full official-scale replication not feasible on8 cores.
- **main_risks:** No maintainer confirmation in fetched source; one engine's magnitude; original hardware far larger; JVM engines differ; setup heavy; benchmark variance; overlap with round-1 ClickBench candidate.
- **falsification_tests:** Show JVM query ranks and normalized suite totals are stable across at least5-10 hot iterations on multiple engines, or show increasing iterations changes no practical leaderboard ordering.
- **plausible_citing_communities:** Database benchmark methodologists; JVM/JIT performance engineers; analytical database vendors/users; statistics and performance-measurement communities.
- **gate_status_guesses:** {G0: uncertain, G1: pass, G2: uncertain, G3: pass, G4: uncertain}
- **strongest_reason_not_10:** No dated decider and official-scale replication needs192vCPUs, far beyond the8-core/60-CPU-hour envelope; the reporter already published the convergence evidence.
- **kill_or_shelve_reason:** Shelve unless a JVM engine can ingest a reduced dataset within16GB and a cheap pilot shows ranking instability. Do not attempt full suite merely to confirm warmup exists.
- **next_action:** Identify the lightest JVM engine in ClickBench with local arm64 support, run five queries at increasing iteration counts as a pilot, and stop if setup exceeds a few hours.

---

## C9-08

- **candidate_id:** C9-08
- **domain:** compiler optimization / machine learning for code / formal verification
- **working_title:** LLM-VeriOpt: Alive2 approval does not guarantee correct loop rewrites
- **contested_question:** An LLM optimizer gated by a formal checker such as Alive2 produces semantically correct accepted rewrites, rather than checker-approved loop rewrites that fail deeper checking or execute with wrong results.
- **current_belief_or_dispute:** The CGO 2026 LLM-VeriOpt paper presents verification-guided reinforcement learning and uses Alive2 both as training reward and output gate. A 2026-12-11 case study by Boyang Yi and Ningning Xu says that in released benchmark outputs,46 of65 checker-approved loop rewrites (71%) fail a deeper Alive2 check and32 produce wrong execution results. Regenerating yields55 of74 refuted. Alive2's default loop bound u=0 raises no warning; deeper bounds cut approved loops from65 to16 of99. The critique says the authors acknowledge the checker limitation. Prompt injection was the smaller issue: hidden instructions caused13 of75 functions to return0 but the checker rejected all13.
- **named_deciding_body:** LLM-VeriOpt authors and artifact maintainers for the code/claims; AICS workshop at AAAI-27 for peer presentation. No standards body or regulator.
- **decision:** Correct gate defaults and reported loop acceptance/performance, issue artifact errata, or rebut the deeper-check interpretation. Workshop presentation is not an enforcement decision.
- **decision_date:** AAAI-27 is 2027-02-16 to23; critique accepted to an AICS workshop, exact workshop day unverified. No correction deadline found.
- **date_confidence:** conference dates confirmed; technical response timing unverified.
- **decision_clock_primary_source:** {"title":"AAAI-27 conference page","url":"https://aaai.org/conference/aaai/aaai-27/","publication_date":"accessed 2026-12-20","relevant_evidence":"AAAI-27 runs February16-23,2027 in Montreal and includes a workshop program. Critique arXiv comments say accepted to an AICS workshop at AAAI-27; exact day not verified."}
- **primary_sources_read:**
  - {"citation":"Yi and Xu, Silent Miscompilation and Prompt Injection in LLM-Based Compiler Optimization: A Case Study","url":"https://arxiv.org/abs/2612.19294","date":"2026-12-11","what_it_establishes":"46/65 accepted loops refuted,32 wrong executions, deeper bound reduces approvals to16/99, prompt injection rejected; accepted AICS workshop at AAAI-27."}
  - {"citation":"LLM-VeriOpt original paper reference in critique","url":"https://github.com/carrotProgrammer/llmveriopt-AE","date":"CGO 2026, pages740-755 per critique bibliography","what_it_establishes":"Original system and artifact; original paper itself not independently read in full here."}
- **closest_existing_work:** LLM-VeriOpt CGO2026 and released artifact; critique arXiv2612.19294; Alive2 bounded translation validation; LLM-Vectorizer and other verifier-gated code models.
- **priority_and_novelty_assessment:** Fresh, consequential, and very cheap to check. The critique is already public, so an independent rerun alone is not novel. New result could classify all65/74 cases by bound, failure mode and execution witness; test whether a fail-closed higher bound catches every error without discarding too many valid rewrites; quantify how reported loop speedups change on corrected outputs. Broader models are optional, not needed for decisive replication.
- **proposed_new_result:** Pin released checkpoint and outputs; independently run Alive2 at bounds0 through a justified higher bound with undecided treated as reject; compile candidates and compare execution on generated and targeted inputs including factorial. Reproduce counts46/65 and32 wrong. Then report corrected acceptance and latency distribution, separating released from regenerated candidates as the critique does.
- **decision_changed:** Independent reproduction supports artifact erratum and changes evaluation practice: report loop results separately and count undecided as failure. Failure to reproduce would weaken the critique. It does not refute verifier-guided optimization generally.
- **data_and_inputs:** llmveriopt-AE released model outputs and harness; Alive2 pinned; CPU compiler toolchain; critique code/data if released. No model inference needed for released-output audit; regeneration needs Qwen2.5-3B LoRA but still CPU-feasible slowly.
- **cpu_feasibility:** High for released outputs and deeper checking. Alive2 checks may be minutes each, total well under60 CPU-hours. Execution witnesses cheap. Avoid full retraining.
- **estimated_cpu_hours:** 5-20 for released-output audit and selective regeneration; more if sweeping bounds across all functions.
- **main_risks:** Critique only one model/checkpoint/benchmark; deeper bound may yield undecided verdicts; execution harness input coverage limited; original authors acknowledge bounded checking; artifact link availability. No formal enforcement body.
- **falsification_tests:** Independently find the46 refutations are not reproducible at the same Alive2 version and bound; or show all32 execution failures were harness artifacts. Conversely find an approved rewrite that still executes incorrectly under fail-closed deeper checking.
- **plausible_citing_communities:** Compiler verification/translation-validation researchers; LLM-for-code and ML compiler communities; formal methods and security of AI agents; CGO/AAAI workshop communities.
- **gate_status_guesses:** {G0: fail, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** Single model, checkpoint and benchmark; authors already acknowledge bounded-checker limitations; critique is public; workshop acceptance does not force artifact correction, so no hard decision consequence.
- **kill_or_shelve_reason:** Shelve if artifact or pinned Alive2 version is unavailable. Do not expand to training or attack optimization.
- **next_action:** Download artifact and critique, run one factorial loop witness, then Alive2 at released and deeper bounds to verify the basic divergence before batch audit.

---

## C9-09

- **candidate_id:** C9-09
- **domain:** compilers / polyhedral optimization / verified compilation
- **working_title:** Pluto 0.13.1 still miscompiles13 of99 PolyBench cases, PolCert catches them
- **contested_question:** Pluto remains a semantics-preserving state-of-the-art polyhedral optimizer whose speedup results are trustworthy, rather than miscompiling thirteen affine-loop benchmarks in its current0.13.1 release.
- **current_belief_or_dispute:** The 2026-12-04 preprint End-to-End Verified Polyhedral Compilation presents PolCert, with verified validators for scheduling, splitting, tiling and parallelization. It says an agentic auditor combining PolCert and differential execution found13 miscompilations in Pluto, all still present in0.13.1, distributed2 affine scheduling,3 tiling,1 parallelization and7 code generation. PolCert retains95.8% of Pluto optimizations (322/336) with median extra compile time0.67s. Example: rectangular tiling moves a read into an earlier tile than its write, reversing dependence. Pluto maintainers' response is not in the fetched sources.
- **named_deciding_body:** Pluto maintainers/authors. No standards body or dated release commitment found.
- **decision:** Confirm and fix thirteen wrong-code cases, qualify affected releases, and decide whether performance claims need re-measurement.
- **decision_date:** Rolling; no public commitment or SLA. arXiv preprint submitted2026-12-04; expected acknowledgement by2027-06-30 estimated only.
- **date_confidence:** unverified timing.
- **decision_clock_primary_source:** {"title":"Li et al., End-to-End Verified Polyhedral Compilation","url":"https://arxiv.org/abs/2612.08368","publication_date":"2026-12-04","relevant_evidence":"Fresh preprint reports13 miscompilations in Pluto0.13.1 and PolCert avoidance. It establishes the claim and date, not a maintainer decision clock."}
- **primary_sources_read:**
  - {"citation":"End-to-End Verified Polyhedral Compilation","url":"https://arxiv.org/abs/2612.08368","date":"2026-12-04","what_it_establishes":"PolCert validators;13 bugs by stage;322/336 optimization retention; median0.7s overhead; source artifact github.com/verif-scop/PolCert."}
  - {"citation":"PolCert artifact","url":"https://github.com/verif-scop/PolCert","date":"linked by preprint; repository not independently audited","what_it_establishes":"Candidate code/proofs for reproduction."}
- **closest_existing_work:** Pluto optimizer and PolyBench/C; prior verified scheduling/codegen; PolCert; differential testing and translation validation. Authors disclose OpenAI Codex and Anthropic Claude use for implementation, proofs and auditing; Rocq checks proofs.
- **priority_and_novelty_assessment:** Directly addresses miscompilation affecting compiler benchmark results, with a fresh artifact and strong CPU-only fit. The13 bugs are already disclosed, so rediscovery is weak. Novel extension: independently classify them, determine which occur on PolyBench inputs or only crafted cases, and estimate whether published Pluto speedups change when those cases are excluded or PolCert is used. Track maintainer confirmation.
- **proposed_new_result:** Pin Pluto0.13.1 and PolCert artifact; rebuild or validate proofs; run the99 benchmarks with timeouts and compare Pluto/PolCert outputs against reference and PolCert golden loops. Independently reproduce all13, publish minimal triggers, affected stages, compiler versions and whether ordinary PolyBench timings are contaminated. Compute PolCert-retained speedups and overhead distribution.
- **decision_changed:** Maintainer confirmation and affected-benchmark analysis would require Pluto errata or fixes and guide users to validate. If bugs require crafted out-of-distribution loops and published PolyBench performance is unaffected, impact is narrower.
- **data_and_inputs:** Pluto0.13.1 source; PolCert artifact and Rocq toolchain; PolyBench/C and extra kernels; C compiler; issue tracker if authors filed bugs. Artifact build may be substantial.
- **cpu_feasibility:** Medium to high. Compiling and running99 small benchmarks is cheap; building Rocq proofs/validators may dominate and could be several CPU-hours. No GPU.
- **estimated_cpu_hours:** 15-45 including artifact build and repeated differential runs.
- **main_risks:** Preprint not peer-reviewed; bug reports may already be filed or fixed on trunk; AI-assisted artifact provenance raises verification burden though proofs are machine-checked; some miscompilations corner cases with limited practical impact; build friction.
- **falsification_tests:** Show an alleged miscompilation was fixed in tagged0.13.1, requires undefined behavior or out-of-contract input, or disappears under the artifact's recorded environment. Conversely confirm one wrong output independently and show affected published workload.
- **plausible_citing_communities:** Compiler correctness and verified-compilation researchers; polyhedral/HPC compiler communities; program-verification and proof-engineering communities; performance-benchmark reproducibility groups.
- **gate_status_guesses:** {G0: fail, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** No dated decider or maintainer confirmation, and the headline finding is already public in the fresh preprint; most bugs may be corner cases that do not alter published speedup rankings.
- **kill_or_shelve_reason:** Shelve if artifact cannot build within a bounded effort or maintainers show all13 require invalid inputs. Do not attempt re-proving PolCert; use it as artifact.
- **next_action:** Check Pluto issue tracker for disclosure/response and inspect artifact build instructions before committing compute.

---

## C9-10

- **candidate_id:** C9-10
- **domain:** numerical kernels / information retrieval / CPU performance
- **working_title:** MaxSim CPU kernels: faster int4 reranking loses up to21% nDCG@10 and libraries compute different functions
- **contested_question:** Low-precision MaxSim latency comparisons are meaningful quality-preserving improvements, rather than comparisons of different scoring contracts that can lose up to21% nDCG@10 and produce invalid scores.
- **current_belief_or_dispute:** LIRK-Bench, submitted2026-12-08, says ColBERT-style MaxSim libraries differ in normalization, clamping and padding. On five CPUs including Apple M3 Max, it checks each implementation against a float64 reference of its own contract. On answerai-colbert-small, whose candidate scores are close, the int4 rule loses up to21% nDCG@10 relative to float32 (3.9% on SciFact,21% on NFCorpus). For ColBERTv2 a pre-registered k=100,0.01 margin test finds int4 non-inferior. NumKong approximate scoring reaches about half its exact score. Checks find two new defects: invalid NumKong scores on Intel AMX CPUs (issue406) and a padding clamp in maxsim-cpu AArch64 build (issue5), plus known maxsim-cpu x86 defect (issue1). sweet-maxsim is1.4-3.3x faster on warm coding-agent calls on all five CPUs, and faster than fastest exact float32 library on fresh BEIR calls on four, PyTorch faster on Intel.
- **named_deciding_body:** Maintainers of sweet-search/sweet-maxsim, maxsim-cpu, NumKong and other compared projects; no central standards body.
- **decision:** Fix defects, document scoring contracts, and qualify benchmark claims comparing kernels with different semantics. Release dates not found.
- **decision_date:** Rolling, no confirmed decision date; expected maintainer triage by2027-06-30 estimated only.
- **date_confidence:** unverified timing.
- **decision_clock_primary_source:** {"title":"MaxSim Is Not One Function: LIRK-Bench","url":"https://arxiv.org/abs/2612.13986","publication_date":"2026-12-08","relevant_evidence":"Reports new defects with issue numbers, quality losses and speedups across five CPUs. Establishes fresh contested claim, not a formal decision clock."}
- **primary_sources_read:**
  - {"citation":"LIRK-Bench preprint","url":"https://arxiv.org/abs/2612.13986","date":"2026-12-08","what_it_establishes":"Contracts, five CPUs including M3 Max,21% relative nDCG loss on NFCorpus, non-inferiority on ColBERTv2, defects, speedup regimes."}
  - {"citation":"Released raw results","url":"https://doi.org/10.5281/zenodo.24983320","date":"linked by preprint, not independently downloaded","what_it_establishes":"Zenodo artifact for verification."}
- **closest_existing_work:** ColBERTv2/answerai-colbert-small, PyLate, maxsim-cpu, NumKong, NextPlaid, sweet-search; existing approximate retrieval and vector-kernel benchmarks.
- **priority_and_novelty_assessment:** Very fresh and directly CPU-measurable, but authors already provide multi-CPU audit. Novel result: independent reproduction on local Apple Silicon and longitudinal verification of the three issue reports; map quality-speed Pareto frontier across score-margin distributions and quantization rules, including when int4 is safe. Do not rerun all36 pages unchanged.
- **proposed_new_result:** Pin released artifact; verify nDCG calculation on at least NFCorpus/answerai-colbert-small and ColBERTv2 control; reproduce int4-versus-float32 ranking differences and warm-call speed ratio on local arm64. Check whether reported maxsim-cpu padding defect exists in current release. Publish a contract-aware decision guide: for a candidate-score margin distribution, when int4 changes top-k and whether speedup compensates.
- **decision_changed:** Independent reproduction supports contract-specific evaluation and fixes. If local results differ, scope claims to tested CPU/model/library versions. It cannot invalidate all low-precision reranking, only unsafe comparisons.
- **data_and_inputs:** LIRK-Bench code/raw results, Zenodo data, public BEIR datasets and ColBERT models, PyTorch CPU and listed libraries, local arm64; optional small x86 cloud for non-AMX cross-check. Intel AMX defect cannot be tested locally.
- **cpu_feasibility:** High for released outputs and BEIR rerank calls; model encoding may take time but datasets small. Warm timing repeats fit8 cores. Avoid claiming cold-cache results.
- **estimated_cpu_hours:** 10-25.
- **main_risks:** Already public and multi-CPU exhaustive; setup/model download and dependency drift; local CPU may differ from M3 Max; speed ratios sensitive to threads/warm protocol; Intel AMX and some hardware paths unavailable; no formal decider.
- **falsification_tests:** Independently reproduce no nDCG loss on answerai-colbert-small under the stated int4 contract, or find ranking loss is due to an implementation bug already fixed rather than inherent quantization. Also test whether speed advantage survives quality parity on close-score candidates.
- **plausible_citing_communities:** Information retrieval and reranking researchers; CPU kernel/HPC engineers; quantization and numerical reproducibility communities; vector-search systems practitioners.
- **gate_status_guesses:** {G0: fail, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** No named body with a dated decision, and the exhaustive critique is already published with code; independent rerun has limited novelty unless it establishes fix status or a new quality-speed rule.
- **kill_or_shelve_reason:** Shelve if artifact dependencies cannot be pinned or only reproduces author numbers with no new generalization. Skip Intel AMX branch on local hardware.
- **next_action:** Fetch artifact metadata, check repository activity and issue406/5/1 status, then run the smallest released result table before full setup.

---

## C9-11

- **candidate_id:** C9-11
- **domain:** databases / vector search / floating-point numerical correctness
- **working_title:** Errpedia: every tested exact k-NN configuration returns mathematically wrong top-10 on some applicable query
- **contested_question:** Exhaustive floating-point vector search returns the mathematically exact top-k neighbors, rather than silently misranking or omitting neighbors because of rounding, overflow or accumulator behavior.
- **current_belief_or_dispute:** Errpedia, submitted2026-11-17, introduces1,616 queries in21 error categories with ground truth from exact rational arithmetic. It evaluates20 widely used library/database configurations in exact or exhaustive mode, k=10, and says every tested configuration returns mathematically incorrect top-10 sets on at least one applicable query. Failures include near-equidistant misranking and incomplete results: one library omits all10 exact matches to an overflow query; several return fewer than k. Examples in the paper include Faiss returning no exact matches on a norm-dot overflow case, Milvus returning9 neighbors, and Elasticsearch failing all78 applicable RL queries. Some errors are acknowledged by implementations; others are new. This is numerical correctness under each implementation's advertised float distance, not a claim that approximate indexes should be exact.
- **named_deciding_body:** Maintainers of the20 tested libraries/databases, including Faiss, Milvus, Qdrant, DuckDB, pgvector, Elasticsearch, Redis, Neo4j and others. No single standards body or coordinated deadline.
- **decision:** Fix distance accumulation, overflow handling and neighbor-count behavior, or explicitly document exact-search numeric limits. Individual project responses not verified here.
- **decision_date:** Rolling, no central date; expected triage by2027-06-30 estimated only.
- **date_confidence:** unverified timing.
- **decision_clock_primary_source:** {"title":"Errpedia: Is Your Exact k-NN Vector Search Really Exact?","url":"https://arxiv.org/abs/2611.22474","publication_date":"2026-11-17","what_it_establishes":"Dataset,20-configuration evaluation and universal at-least-one-failure result; no formal decision clock."}
- **primary_sources_read:**
  - {"citation":"Errpedia preprint","url":"https://arxiv.org/abs/2611.22474","date":"2026-11-17","what_it_establishes":"1,616 queries,21 categories, exact rational ground truth,20 configurations, all fail at least one query, examples of omitted matches/fewer-than-k."}
  - {"citation":"Errpedia dataset","url":"https://github.com/dynos01/errpedia","date":"linked by preprint; repository not independently audited","what_it_establishes":"Public reproducible benchmark."}
- **closest_existing_work:** Faiss known rounding FAQ; vector DB exact-search implementations; numerical analysis of floating-point distances; ANN-Benchmarks focuses approximate recall, not this exactness audit.
- **priority_and_novelty_assessment:** Very fresh, broad practical impact and unusually cheap decisive tests. Authors already scanned20 systems, so rediscovery is weak. Novel result: longitudinal re-audit of current versions after disclosure, classify which failures persist, and measure downstream top-k ranking changes on realistic embedding distributions rather than adversarial categories alone. A public scorecard with reproducible fixes could matter quickly.
- **proposed_new_result:** Run released dataset locally on current pinned versions available for arm64, starting DuckDB, pgvector, Faiss CPU, NumPy/SciPy, Redis if practical. Verify exact rational ground truth on a sample, record pass/fail by category and returned count, and retest versions as fixes land. Separately sample public embeddings to estimate incidence of close-score/overflow cases and nDCG or downstream changes, avoiding claims of universal failure on ordinary data.
- **decision_changed:** Persistent failures in current releases justify conformance tests and documentation. Fixes would validate the benchmark's usefulness. Realistic-data incidence below material threshold would scope the problem to adversarial edge cases.
- **data_and_inputs:** Errpedia GitHub dataset1,616 queries; exact arithmetic checker; CPU builds of several tested configs; public embedding sample optional; no GPU.
- **cpu_feasibility:** Very high. Dataset has22,501 base vectors and small queries; exhaustive search is seconds to minutes per config. Setup of database servers dominates, not compute. Can cover several configs within budget.
- **estimated_cpu_hours:** 4-15.
- **main_risks:** Paper already exhaustive; rapid fixes make results stale; some configs hard to install on arm64; advertised semantics may explicitly allow floating-point ties; universal “all fail” can sound more dramatic than practical incidence. No formal decider.
- **falsification_tests:** Find a current configuration passing all applicable queries under its stated float contract, or show a reported failure depends on an unintended API mode. Independently reproduce at least one omitted-neighbor result against exact rational ground truth.
- **plausible_citing_communities:** Vector database and search-engine engineers; numerical analysis/floating-point researchers; database benchmarking and reproducibility communities; ML retrieval and recommender-systems practitioners.
- **gate_status_guesses:** {G0: fail, G1: pass, G2: pass, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** No standards body or dated coordinated decision, and the authors already released both benchmark and universal-failure claim; independent work can only audit persistence and practical incidence.
- **kill_or_shelve_reason:** Shelve if current releases already fix most cases before scouting starts. Even then a short verification note may be useful but not a 60-hour mission.
- **next_action:** Clone dataset, run exact-rational ground truth and DuckDB/Faiss CPU cases, then check upstream issues for responses.

---

## C9-12

- **candidate_id:** C9-12
- **domain:** programming languages / JavaScript / IEEE floating-point numerics
- **working_title:** TC39 fused multiply-add: hardware accuracy and speed versus slow portable fallback
- **contested_question:** Adding a correctly rounded fused multiply-add to ECMAScript provides essential numerical accuracy and performance without an unacceptable slow software path on CPUs lacking FMA hardware.
- **current_belief_or_dispute:** TC39 proposal-fma is Stage2.7. Its README says fused multiply-add is a basic IEEE754 operation supported by modern hardware and other major languages, essential for correctness and performance in dot products, matrix multiplication, polynomials and neural networks. It also says FMA is difficult to implement as a library and requires hundreds of lines of slow tricky code. That creates the quantitative tension: JavaScript engines must return bit-correct fused results on x86-64, AArch64 and other targets, but hardware FMA is not universal and a software path may cost many times more than separate multiply/add. No explicit opposing paper or engine cost measurement was found in fetched primary sources; the dispute is partly inferred from the proposal's own portability warning. Renamed back to `Math.fma` after November2026 discussion.
- **named_deciding_body:** Ecma TC39 committee.
- **decision:** Advance proposal-fma from Stage2.7 toward Stage3/4, or request specification changes. Stage3 advancement is plausible, Stage4 not yet scheduled.
- **decision_date:** Next meeting2027-02-01 to04, confirmed. Proposal advancement deadline2027-01-22. No FMA vote was listed on the fetched agenda; specific action unverified.
- **date_confidence:** meeting dates confirmed; vote not tabled.
- **decision_clock_primary_source:** {"title":"Agenda for the118th meeting of Ecma TC39","url":"https://github.com/tc39/agendas/blob/main/2027/02.md","publication_date":"accessed2026-12-20; meeting2027-02-01/04","relevant_evidence":"Confirms dates and advancement deadline. Proposals table was empty at access, so FMA advancement is not confirmed."}
- **primary_sources_read:**
  - {"citation":"TC39 proposal-fma README","url":"https://github.com/tc39/proposal-fma","date":"Stage2.7; accessed2026-12-20","what_it_establishes":"IEEE754 semantics, modern hardware claim, correctness/performance motivation, slow software-library warning, rename history."}
  - {"citation":"TC39 active proposals","url":"https://github.com/tc39/proposals","date":"accessed2026-12-20","what_it_establishes":"FMA listed Stage2.7."}
  - {"citation":"TC39 February2027 agenda","url":"https://github.com/tc39/agendas/blob/main/2027/02.md","date":"accessed2026-12-20","what_it_establishes":"Meeting clock and empty proposals table at fetch."}
- **closest_existing_work:** proposal-fma draft spec; C/C++ `fma`, Java `Math.fma`, Python `math.fma`, Rust `mul_add`; hardware FMA instruction sets; fdlibm/libm software FMA implementations.
- **priority_and_novelty_assessment:** High timing only if advanced in February; currently more watchlist than lead. Novel useful result would be a cross-platform cost and accuracy audit for a JS engine implementation strategy: hardware instruction where available, exact software fallback otherwise; quantify throughput and bit-exactness. Testing C libm alone is only a proxy and may not predict engine code.
- **proposed_new_result:** First benchmark native hardware FMA versus separate multiply/add and exact software FMA on arm64 and x86-64 with and without FMA flags, for scalar and vector dot products, checking exact rounding against MPFR. If an engine prototype exists, measure JavaScript call overhead and whether JIT recognizes the intrinsic. Report speedup and slowdown distributions plus cases where fused result differs from unfused by one ulp or avoids cancellation.
- **decision_changed:** A small hardware win and bounded software penalty supports implementation feasibility; catastrophic fallback cost on common deployed CPUs would justify performance caveats or implementation guidance. Purely native proxy results should not decide TC39 vote.
- **data_and_inputs:** Proposal draft; libm/MPFR or equivalent exact reference; GCC/Clang on arm64 and x86 cloud; engine source or experimental build only if available; deterministic numerical kernels.
- **cpu_feasibility:** Medium-low for decisive ECMAScript claim. Native FMA benchmarks are easy, but patching or building a JS engine with `Math.fma` may exceed60 CPU-hours and no prototype was verified. Software exact FMA can be very slow; cap problem sizes.
- **estimated_cpu_hours:** 5-15 for native proxy; 40-80 or unknown for actual engine prototype, risking budget.
- **main_risks:** No tabled vote; no public opposing measurement; no confirmed engine prototype; Stage2.7 may sit; proxy may mislead; exact software FMA algorithms vary; platform CPU availability.
- **falsification_tests:** Find an available engine build already implementing `Math.fma` with bit-exact results and overhead under, say,2x separate operations across both architectures; or show software fallback is orders of magnitude slower on a mainstream CPU without FMA. Either would sharpen the claim.
- **plausible_citing_communities:** TC39 delegates and JavaScript engine implementers; floating-point/numerical-analysis researchers; WebAssembly/native numerical library developers; browser performance engineers.
- **gate_status_guesses:** {G0: uncertain, G1: uncertain, G2: uncertain, G3: uncertain, G4: pass}
- **strongest_reason_not_10:** No confirmed vote and no verified engine prototype; the tension is acknowledged by the proposal rather than shown by a public dispute, and a C proxy may not be decisive for ECMAScript.
- **kill_or_shelve_reason:** Shelve unless FMA appears on a TC39 agenda with an advancement request or an engine prototype becomes available. Do not build a browser engine for this scouting mission.
- **next_action:** Check the January advancement deadline and February agenda for proposal-fma; meanwhile inspect whether any local JS engine exposes `Math.fma`.

---

## Bottom line

The only candidates combining a confirmed near-term collective decision, a concrete disputed quantitative claim and a genuinely new CPU experiment are **C++26 contracts (C9-01)** and the JDK 28 runtime JEPs, especially **ZGC (C9-04)** and **Valhalla (C9-03)**. The database and compiler-correctness findings are sharper scientifically but mostly lack a dated decider. IEEE P3109 remains strong on process but is a round-1 repeat with final-text access risk.
