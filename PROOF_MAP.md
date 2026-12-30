# Map of the proofs

This file has four parts. For Part I it shows which step of the paper uses which earlier result, and where the step is carried out; the numbers are those of Part I, the same as in Version 1.2, and `CHANGES.md` says which numbers moved in earlier versions. For Part II it shows, chapter by chapter, where the proofs are and their status. For Part III it shows for each chapter the result, its status, the results used and the program. For Part IV it shows for each chapter the result, its status, the notes of the supplement and the program. The papers contain the full statements.

# Part I

## Results taken from earlier papers

- **Chaudhury, Garg and Mehlhorn, "EFX Exists for Three Agents", arXiv:2002.05119v3.** The analysis of envy and champions for three agents (Corollary 7, Lemma 15, Observation 16 and Section 4), and the existence of a complete EFX allocation for three additive agents.
- **Li, "EFX exists for four agents along a cycle or at most ten goods", arXiv:2612.36871v1.** The structure of a favorite offer without a complete witness (Sections 2 to 5, 7.1 and 7.2 with Appendix A, among them Lemmas 4 and 5, equation (12) and the reassignment table), and Theorem 4, the complete-witness theorem, with its proof in Section 5 and Appendix B: a complete witness for a favorite offer gives a complete EFX allocation for all four agents. These parts hold for any number of goods. Section 5 of the paper also uses the opening of his Section 7 (the largest value that an agent can have in a partial EFX allocation is that of her favorite offer) and, in Proposition 10, his Propositions 1 and 2 (Sections 7.2 and 7.3). His Theorem 2 (at most ten goods) is not used. All this is at present in a preprint that has not been refereed.

## The chain

1. **Theorem 5, prescribed-two completion (Appendix A).** Uses the three-agent analysis of Chaudhury, Garg and Mehlhorn. Their updates settle every case except one envy graph with two sources. In that graph they settle one of the three possible protected pairs; Appendix A treats the other two.
   - Section A.1: at most eight goods.
   - Section A.2: nine goods. It uses A.1 when at most seven goods are assigned, and in one step for a triple sink after one good is taken out.
   - Section A.3: the process ends, because the sum of the two protected utilities, and then the third utility, increases at every step. The same section extends the result to nonnegative values by a perturbation that keeps the starting allocation EFX.
2. **Setting for a counterexample (Section 3).** Uses Li's structural results, but not his finite calculations for ten goods. In a counterexample no favorite offer has a complete witness (Li's Theorem 4). Then a favorite offer has at least two goods and leaves at least seven goods outside it; with eleven goods it has two, three or four goods.
3. **No favorite offer with exactly seven goods outside it (Appendix B).** Uses step 2 and the bounded ratio. The two shapes of the seven goods are treated in turn. With eleven goods this excludes favorite offers of size four; the argument does not use the size of the offer.
4. **No favorite offer of size three with eleven goods (Appendix C).** Uses step 2 and the bounded ratio.
   - Section C.1: the bundle T is a single good.
   - Section C.2: T has two goods; five paragraphs, one for each way in which the first proposed reassignment can fail.
5. **Lemma 6, favorite offers have size two with eleven goods.** Uses steps 3 and 4. In every case both endpoint agents gain and the agent with the bounded ratio does not lose, which contradicts the choice of the witness in step 2.
6. **Corollary 2, four agents with one bounded ratio (Section 3).**
   - Positive generic values: step 3 leaves at least eight goods outside the offer, so there is nothing to show for nine goods or fewer. With ten goods the offer has two goods. With eleven goods step 4 excludes size three, and the offer again has two goods.
   - Theorem 5 completes the allocation of the eight or nine goods outside the offer and protects the two agents with unrestricted values; the bounded ratio takes care of the third agent; Li's Theorem 4 finishes the argument.
   - Values with ties or zeros: a limit over nearby instances.
   - An agent who values all goods at zero: existence for three agents.
7. **Lemma 7, one exposed good (Section 4).** Uses Theorem 5 and Li's Theorem 4.
8. **Proposition 8, ranks in a favorite offer (Section 4).** Uses Lemma 7 and the setting of step 2.
9. **Corollary 9 (Section 4).** Uses Proposition 8.

Lemma 7, Proposition 8 and Corollary 9 do not use the bounded ratio. Proposition 8 and Corollary 9 are statements about a hypothetical counterexample. All three assume positive generic values.

## The results added in Version 1.1

10. **Lemma 25, either endpoint qualifying (Appendix D).** Uses only Li's Lemmas 4 and 5 and his Section 7.1. For a favorite offer of three goods and an envied bundle of two goods, no endpoint of the envy edge satisfies the condition of Theorem 3. Three cases: the envier qualifies; the envied agent qualifies with a retained block of one good; the envied agent qualifies with a retained block of two goods.
11. **Theorem 3, two agents with one possibly low good (Appendix D).** Rests on Li's Sections 2 to 5 and 7.1 with his Appendices A and B, and on Lemma 25. It uses neither Theorem 5 nor Lemma 7 or Proposition 8, and not Li's Theorem 2.
    - Positive generic values, any number of goods up to eleven: the chooser is taken so that at least one endpoint qualifies. Counting goods excludes favorite offers of two goods and envied bundles of one good. What is left has at least eight goods outside an offer of at least three goods, hence eleven goods, an offer of three goods and an envied bundle of two. Lemma 25 excludes this.
    - Ties, zeros and equality in the condition: a limit over nearby instances.
12. **Proposition 10, no two favorite offers reached at once (Section 5).** Uses the setting of step 2, the opening of Li's Section 7 and his Propositions 1 and 2; it strengthens the second.
13. **Proposition 11, packing of the goods outside an offer (Section 5).** Uses Li's Lemmas 4 and 5, his reassignment table and Proposition 8. **Corollary 12** follows by counting.
14. **Corollary 13, one qualifying agent is the bystander (Section 5).** Uses Proposition 11, Lemma 25 and the counting of step 11.
15. **Theorem 14, the selected chamber (Section 5 and Appendix E).** Uses Corollary 13 (and through it Lemma 25), Proposition 8 and one exact computation. The computation excludes favorite offers of three goods with an envied bundle of two goods.
16. **Propositions 15 and 16 (Section 5).** Use Theorem 14, and so depend on its computation, with Corollary 13, the reassignment table and Li's Lemma 4. Proposition 15 also uses Propositions 10 and 11; Proposition 16 uses Proposition 15.
17. **Theorem 26, threshold graphs with matching number one (Appendix F).** Uses Corollary 9, Li's Lemmas 4 and 5, his Section 7.1 and his Theorem 4, with explicit complete witnesses in every case. It uses nothing from Section 5. It uses neither a bounded ratio nor a computation.

All results of steps 10 and 12 to 17 are statements about a hypothetical counterexample with positive generic values.

## The results added in Version 1.2

18. **Theorem 1, one agent with pair dominance (Appendix G).** Lemma 33 goes through the constructions of Appendices B and C and replaces each use of the bounded ratio by a comparison of distinct goods: for a chooser other than the restricted agent at least eight goods lie outside the favorite offer, and an offer with exactly eight goods outside it does not have three goods. So the offer has two goods for every number of goods up to eleven, and the proof ends as in step 6, with Theorem 5 and Li's Theorem 4. Ties and zeros: a limit over nearby instances. Corollary 2 is a special case, and its proof in step 6 does not use Theorem 1.
19. **Theorem 4, three agents with two possibly low goods (Appendix H).** Uses the setting of step 2, the bound (2) and part 1 of the proof of Lemma 25, with the sum of the three smallest values in place of the bound there. Counting goods leaves only eleven goods, an offer of three goods and an envied bundle of two. Like step 11 it rests on Li's Sections 2 to 5 and 7.1 with his Appendices A and B.
20. **Theorem 17, common favorite and matching number at most one (Section 6, with its proof in Appendix F).** Uses Theorem 26 and, after it, the four roles of a chooser (Lemma 27), Lemma 28 (either all centers complete their leaves or none does), Proposition 29 (none), Lemmas 30 and 31, and Proposition 32 (all). It uses Li's results as Theorem 26 does, and also the table of his Section 7.2.
21. **Theorem 18, two favorite goods (Section 6 and the supplement).** Uses Theorem 5, Lemma 7, Propositions 8 and 10, the bound (2), and Li's Lemmas 4 and 5, Theorem 4, the opening of Section 7, and Sections 7.1 and 7.2. The supplement has these parts:
    - T-score: the bound on the goods outside a favorite offer in three of the four rows.
    - T-exposure and T-bridge: completion of a partial witness with one exposed good, by Theorem 5.
    - T0b: the ranks of the companions for two disjoint side offers. Uses T-score and T-exposure.
    - T-reserves: packing of safe offers. It is proved there from the definition of the largest value that an agent can have.
    - T0a: no split at the active thresholds. Uses T0b, T-reserves and Proposition 10.
    - T0: four side offers. Uses T0b, T0a and T-bridge.
    - T2: both side offers in one group. Uses T-score and T-bridge.
    - T3: a side chooser whose mate is cross. This is also proved in the paper.
22. **Lemma 19 and Proposition 20 (Section 6).** Lemma 19 uses Li's ranks. Proposition 20 is a case of Corollary 23, which is proved in Section 7 without either of them.
23. **Theorems 21, 22 and 24 (Section 7 and Appendix I).** Use the three-agent analysis of Chaudhury, Garg and Mehlhorn and a matching argument that is proved in the text. They use nothing from Li. **Corollary 23** uses Theorem 22 and Li's Theorem 4; for at most thirteen goods Theorem 24 takes the place of Theorem 22.

The results of steps 20 to 22 and Corollary 23 are statements about a hypothetical counterexample with positive generic values. All steps from 18 to 23 are hand arguments.

## Computations

Steps 1 to 14 and 17 to 23 use no computation. The programs `replay_source2_quad.py` and `replay_sink_323.py` in `code/` corroborate two sub-branches of Section A.2, both for the protected pair 2,3; `code/README.md` describes them. Li's Theorem 2 (at most ten goods, partly computer-assisted) is earlier work; no proof in the paper uses it.

Theorem 14 rests on the computation in `code/ratio3_chamber/`: a formula in linear arithmetic over the reals with 1021 conditions, each a necessary condition on a counterexample in the chamber, which the solver Z3 finds unsatisfiable. The folder also holds a certificate for each of the two shapes; exact arithmetic and propositional solvers confirm the answer from it without Z3. The conditions themselves are derived in Appendix E. Propositions 15 and 16 describe what is left after it. `code/verify_wider_scope.py` gives two examples for Theorem 3, and `code/verify_revision3.py` gives examples for Theorems 1, 4 and 24; they are not part of a proof.

# Part II

Common start: Section II.0 gives the terms, the structure of an incomplete witness after Li (2026), and Theorem II.0.1 (three additive agents, one good and three thresholds), which Chapters 1 and 2 and the proof details of Chapter 17 use. "Argument" means a proof without a computation. "Computer-assisted" means that the proof uses recorded solver answers or a recorded finite certificate.

| Chapter | Subject | Main statements | Where the proof is | Status |
| --- | --- | --- | --- | --- |
| 1 | Four agents, any number of goods: few low values, equal dominant goods, pivot goods | II.1.3 to II.1.9 | Part II; supplement, sections "Six-spare double pivots: the role filter" and "One double six-spare pivot row suffices", and Notes N1 to N4 and N29 to N33 | argument |
| 2 | Four agents, one agent whose largest value is at most the sum of her three smallest values (at most eleven goods); a common ranking (at most twelve goods); agreeing signed comparisons | II.2.2 to II.2.18, among them II.2.12, II.2.14, II.2.15 | Part II; supplement, the sections from "One positive row of ratio at most three" to "Bundles for the distinguished row: caps of sizes three and four", and Notes N5 to N28, N38 and N39; `code/part2/r02` | Theorem II.2.12 computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 3 | Completion with the given bundles left in place: exact criteria and complexity | II.3.1 to II.3.4 | Part II; supplement, section "Frozen seeds: exact criteria" | argument |
| 4 | Completion with enough common least-valued goods | II.4.1 to II.4.4 | Part II; supplement, sections "A sufficiently abundant common currency stock" and "Sharp uniform-currency augmentation for intact base bundles" | argument; one-good lemma: also in Nara3544 (15 December 2026) and Dugongue (16 December 2026) |
| 5 | A common favorite good and personal central goods, one agent unrestricted | II.5.1, II.5.2 | Part II; supplement, section "Personalized centers with one unrestricted agent", and Notes N34 to N37 | argument |
| 6 | Three agents: how much utility can be retained | II.6.1, II.6.2 | Part II; supplement, section "Retention bounds for three agents" | argument |
| 7 | A strict pattern in every failure of completion, and conditions that exclude it | II.7.1 to II.7.6 | Part II | argument |
| 8 | Agents who agree outside a few bundles or goods; few goods left unassigned | II.8.1 to II.8.3 | Part II; `code/part2/r08_personal_uplift_exact.py` | argument; one example by exact enumeration |
| 9 | One agent with an unknown valuation; three binary agents | II.9.1 to II.9.6 | Part II; supplement, section "Three binary additive rows: the exact certificate"; `code/part2/r09` | Theorem II.9.6 computer-assisted (finite certificate, recorded check); the others argument; insertion of small goods without the unknown agent: AFTD Project, Dugongue, Li |
| 10 | Completion with required comparisons without envy | II.10.1, II.10.2 | Part II; `code/part2/r10_base_exact.py` | argument; one example by exact enumeration |
| 11 | Two groupings of the goods, EFX under every permutation | II.11.1, II.11.2 | Part II; supplement, section "Two physical grouping systems and block dispersion" | argument |
| 12 | Bundles of equal size: complexity and a sharp factor | II.12.1, II.12.2 | Part II; supplement, section "Balanced EFX with fixed bundle size: complexity" | argument |
| 13 | Agents with quotas | II.13.1, II.13.2 | Part II | argument |
| 14 | One agent who accepts every bundle once she holds two or three goods | II.14.2 to II.14.4 | Part II | argument |
| 15 | A normal form for counterexamples, and exclusions at it | II.15.1 to II.15.3 | Part II | argument |
| 16 | Two monotone agents; agents with one shared valuation | II.16.2 to II.16.4 | Part II | argument |
| 17 | The largest number of goods for completion above prescribed levels | II.17.1 to II.17.4 | Part II; supplement, "Proof details for Chapter 17", and Notes N40 and N41; `code/part2/r17` | the bound of nine goods for three agents computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 18 | Two agents: the EFX factor against the share of utility kept | II.18.1 | Part II | argument |
| 19 | Three additive agents: completion without loss at the factor 1/sqrt(2) | II.19.1 | Part II; `code/part2/r19_upper_exact.py` | argument; the upper bound 474469/660018 by exact enumeration of one example |
| 20 | EFX for comparisons along a graph | II.20.1, II.20.2 | Part II | argument |

Theorem II.2.12 uses Lemma 6, Corollary 13 with Lemma 25, Theorem 14, and Propositions 15 and 16 of Part I. No step of Part I uses Part II.

# Part III

The proofs are in `paper/efx_part3_pair_demand_frontiers_complexity.pdf`, each in its own chapter; no chapter uses a theorem of another chapter unless the table says so. "Conditional" means that the proof uses the named statements of the preprint of Bu, He, Jin and Tao (arXiv:2612.45371), which is not refereed. "Verified computation" means an exact finite enumeration by the program named. All other programs give examples or test small cases, and no proof uses them. The programs are in `code/part3/`.

| Chapter | Result | Status | Results used | Program |
| --- | --- | --- | --- | --- |
| 1 | For two or more known agents with monotone values it always exists exactly when m <= n+3 for k = 1, and when m <= n+k for k >= 2; for one known agent, always. k = 1: also in Dugongue, `AdditiveEFX/negative/Proof.md` (14 December 2026), and Nara3544, `SECRETIVE.md` (15 December 2026). | proved | Hall's theorem | `remaining_A_B_D_H_I_J_L_controls.py`, line A: the example with six goods |
| 2 | Two agents, 2k+1 goods: at least a constant times binom(2k+1,k)/k value queries for deterministic algorithms, and a constant times the square root of binom(2k+1,k)/k for randomized ones. With additive values and many agents who must be envy-free, deciding existence is strongly NP-complete, also for identical values. | proved | NP-hardness of 3-PARTITION and PARTITION; the reduction to a local search on a graph is that of Plaut and Roughgarden | the same program, line B: the query part, one small case |
| 3 | Automatic for an envy-free allocation if the rescaled values of all agents agree outside one good; coNP-complete for two agents if they differ on two goods, and for an EFX allocation already on one good; strongly coNP-complete with many agents and two goods each. | proved | NP-hardness of PARTITION and of a numerical matching problem | `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`, line C: small yes and no cases |
| 4 | Exists for all positive additive values of spread at most R exactly when m <= n, or m = nq with q >= 2 and R <= q/(q-1), or R = 1. Deciding existence is strongly NP-complete for values near one another. | proved | linear programming duality; NP-hardness of 3-PARTITION | `remaining_A_B_D_H_I_J_L_controls.py`, line D: examples without such an allocation |
| 5 | Polynomial for at most two agents, NP-complete for every fixed number of at least three. If the spread is at most 2 such an allocation always exists; above 2 it can fail. | proved | the NP-completeness theorem of Aziz, Schlotter and Walsh for necessary envy-freeness | `efx_ordinal_exact_prefix_factor_checker.py`: two ways to compute the factor of a given allocation agree |
| 6 | For three agents, four goods and values arbitrarily close to one another there may be no lottery over complete EFX allocations that is envy-free in expectation. Whether the statement extends to more agents is left open. | proved | none | `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`, line F: all 81 allocations of three instances |
| 7 | (a) Three additive agents: each loses at most her value of one unassigned good. (b) Four or more agents: no finite multiple suffices. (c) Three agents of whom two must lose nothing: no finite multiple suffices for the third. (d) For three agents the coefficient in (a) cannot be below 1/2. | (a) conditional on Theorem 9(i) and Lemma A.8(i) of Bu, He, Jin and Tao; (b) and (c) rest on a verified computation; (d) proved | as stated in the column on status | the same program, line G: for (b) and (c) all 3^9 = 19683 allocations of one instance; for (d) one instance |
| 8 | Randomized rules that always return a complete EFX allocation: the share secured to a truthful agent is (2k+1)/(4k) for values with subadditivity constant k and m >= 4, which is 3/4 for additive values; deterministic rules 1/(2k). Deterministic strategyproof rules: EFX factor 1/(m-2) for m >= 4. | proved | for the strategyproof part, a published characterization of truthful rules for two agents (arXiv:1705.10706); for its extension to n agents, a published theorem on rules with quotas (arXiv:2411.11131) | `remaining_A_B_D_H_I_J_L_controls.py`, line H: 4096 profiles with values 1 and 2 |
| 9 | (a) Any monotone fourth agent: every EFX comparison holds except at most one, which holds with factor (1+sqrt(13))/6. (b) Complete EFX for a fourth agent with at most two values on nonempty bundles, for some cases with the values 0, 1, 2, and for matroid rank functions of rank at most two. (c) Complete EFX for a fourth agent whose valuation has a strictly cancelable refinement or is a matroid rank function. | (a), (b) proved, given results of the preprint of Li (2026); (c) conditional on the lemmas of Bu, He, Jin and Tao that are listed in the chapter | Li (arXiv:2612.36871); for (c) also Bu, He, Jin and Tao (arXiv:2612.45371) | the same program, line I: one cancelable order that no additive valuation gives |
| 10 | Two agents, m = 2k goods: such an allocation always exists and each property alone is easy, but finding both takes exactly binom(m,k) value queries in the worst case, and is NP-hard when the valuation is given as an explicit coverage function. | proved | NP-hardness of MAX COVERAGE and MAX CUT | the same program, line J: the family of valuations for six goods |
| 11 | A complete EFX allocation exists for any finite number of goods and all nonnegative weights. Partial EFX allocations can be completed without loss for at most three agents and with factor 1/2 for four; no factor above 1/2 holds for four or more. Five pair-demand agents without a condition are not covered. | proved | none | `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`, line K: the examples for the factor 1/2; `pair_demand_nine_goods.py`: the example with nine goods |
| 12 | The least number of copies that allows an EFX and fractionally Pareto optimal allocation is at most of order R^(n-1) for within-agent spread R and fixed n, and this order is reached. For fixed values such an allocation exists as soon as every type of good is abundant. EFX alone with enough copies was shown before by Dugongue (6 December 2026); the result here adds fractional Pareto optimality. | proved | existence of equal-income market allocations (a standard result) | `remaining_A_B_D_H_I_J_L_controls.py`, line L: two agents and two types |
| 13 | The EFX factor that can be kept, for positive additive values: 1 if n = 1, m <= n or (n,m) = (2,3); 1/2 for n = 2 and m >= 4; 0 as an infimum for n >= 3 and m >= n+1. With two types of goods it is at least 1/n. | proved | none | `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`, line M: the examples |
| 14 | A complete EFX allocation exists, and is found in polynomial time for rational weights, if every agent has unit demand or pair demand and all pair-demand agents except at most two have tiered weights. No example is known here in which EFX fails without the condition. | proved | bipartite matching | `efx_ordinal_N_two_arbitrary_tier_exact_fixture_checker.py`: five given allocations |
| 15 | An EFX and (integrally) Pareto optimal allocation exists. For rational values it is found in polynomial time: for m >= n, O(n^3 m^2 + n^2 m^2 log m) exact operations on numbers of O(b + log m) bits, where b is the largest bit length of a value. | proved; an independent proof of a result made public earlier the same day by Davidiuk and Ignatiev | none | existence: `O_unrestricted_same_interval_controls.py`, `efx_O_UNRESTRICTED_EXACT_FINITE_CHECKER.py`; algorithm: `efx_O_HARMONIC_EXACT_ALGORITHM_SOURCE.py`, `O_harmonic_bounded_deterministic_controls.py`, `efx_personalized_harmonic_sweep.py`, `chapter15_second_implementation/` |

Where the preprint of Bu, He, Jin and Tao enters:

- Chapter 7 (a): Theorem 9(i) and Lemma A.8(i), both on three agents with prescribed levels. The parts (b), (c) and (d) do not use the preprint.
- Chapter 9 (c): the lemmas of its proof for four agents that are listed in the chapter. The steps in which the additivity of the fourth agent is used are proved again; the others are assumed. For matroid rank functions of rank at most two the result does not need the preprint.
- No other chapter uses it.

For four agents who all have pair demand, the existence statement of Chapter 14 is contained in Chapter 11. Chapter 15 has two proofs of its own: the existence proof, and the algorithm, which uses the condition for Pareto optimality from the existence proof. The condition that limits low-valued goods is the same as in the work of Davidiuk and Ignatiev (https://github.com/VladimirDav/efx-po-personalized).

# Part IV

The proofs are in `paper/efx_part4_pareto_efficiency_capped_demand_complexity.pdf`, each in its own chapter, and for eight chapters also in `paper/supplement_part4_proof_notes.pdf` ("Notes"). "Conditional" means that the proof uses a theorem of an unrefereed preprint. No proof uses a program. A program that is named gives examples or tests small cases. The programs are in `code/part4/`.

| Chapter | Result | Status | Notes, results used | Program |
| --- | --- | --- | --- | --- |
| 16 | If the goods are of at most t types, positive additive agents have a Pareto optimal allocation that is alpha-EFX with alpha = min(1/t, 1/3)/(t+1)^2, for any number of agents and goods; 1/9 for t <= 3. | proved in the text | none | none |
| 17 | For strictly monotone valuations and m <= n+2 an EFX and Pareto optimal allocation always exists, with a polynomial number of value queries. For every n >= 2 and m >= n+3 there are strictly monotone valuations, not additive, without one. | proved in the text and the notes | Notes 17.1 to 17.11 | `efx_c2_strict_monotone_bounded_search_20261229.js`: a recorded search on small cases, no part of the proof |
| 18 | For at most three types of goods and nonnegative rational additive values, a complete EFX allocation is computed in polynomial time in the number of goods. | conditional: existence and fairness are the theorem of Song (arXiv:2612.43424), an unrefereed preprint | The existence theorem of Song (arXiv:2612.43424) | none |
| 19 | Valuations by the best pair, among them pair demand, with at most k different rankings: a partial EFX allocation extends without loss for anybody if at most max(0, floor(k/2) - 1) goods stay unallocated, and this number is exact. For at most three rankings all goods are allocated. | proved in the text and the notes | Notes 19.1 and 19.2 | none |
| 20 | A complete EFX allocation for any number of agents and goods when each agent has two levels of single goods and three levels of pairs of her own. | proved in the text | none | none |
| 21 | Identical k-demand agents, t = min(nk, m): every EFX allocation reaches at least the share nk/(nk + max(0, t-n-k+1)) of the largest total value, and this is sharp. EFX together with Pareto optimality is always possible exactly when t <= n+k-1; otherwise no positive factor is. | proved in the text | none | `finite_controls.py`: one example |
| 22 | Identical k-demand agents: the best EFX factor under Pareto optimality is computed in polynomial time for k = 2, and it is strongly NP-complete to decide whether an EFX and Pareto optimal allocation exists for every fixed k >= 3. | proved in the text | none | `finite_controls.py`: one example |
| 23 | For two types of goods and nonnegative additive values there is a fractionally Pareto optimal allocation that is EFX up to the golden-ratio factor (sqrt(5)-1)/2, and no larger factor holds in general. | proved in the text | none | none |
| 24 | A complete EFX allocation for any number of agents when nk-1 goods are favorites of every agent and at most n+2 further goods are arbitrary. | proved in the text | none | none |
| 25 | Two positive additive agents always have an EFX and Pareto optimal allocation; finding one is NP-hard. The same holds for finding an explicit lottery over such allocations that is envy-free in expectation. | proved in the text | none | none |
| 26 | The golden-ratio factor of Chapter 23 holds, and is sharp, when the columns of values of the goods lie on two rays, with any weights; the allocation is computed in polynomial time. | proved in the text | none | none |
| 27 | An EFX and Pareto optimal allocation exists when the goods are copies of one high good and weighted goods of a second ray, each worth to every agent at most the high good. | proved in the text | none | none |
| 28 | Two positive values for each agent and prescribed bundle sizes, the least s and the largest Q >= 2: the best EF1 factor under Pareto optimality among all allocations is min(1, s/(Q-1+floor((Q-1)^2/4))). | proved in the text | none | none |
| 29 | Four additive pair-demand agents and a partial EFX allocation into pairs: it can be completed so that three chosen agents keep their values and the fourth keeps 3/4 of hers and the value of her best single good. The factor 3/4 is sharp. | proved in the text and the notes | Notes 29.1 to 29.4 | `finite_controls.py`: one example |
| 30 | An EFX and Pareto optimal allocation exists when all agents agree with one strictly monotone ranking of the bundles wherever that ranking is strict, and break its ties as they like. | proved in the text and the notes | Notes 30.1 and 30.2 | none |
| 31 | Four positive additive agents and seven goods have an EFX and Pareto optimal allocation. | proved in the text and the notes | Notes 31.1 to 31.20 | none |
| 32 | A complete EFX allocation exists when each agent has at most two values for bundles of two or more goods; the values of single goods are arbitrary. | proved in the text | none | none |
| 33 | Two types of goods: an allocation is Pareto optimal exactly when no two agents can improve by trading, and this is checked in polynomial time. Three types, with the numbers of copies written in binary: checking Pareto optimality is coNP-complete. | proved in the text | none | `finite_controls.py`: fifteen small cases |
| 34 | A complete EFX allocation exists for monotone valuations that depend on the best pair, if one agent values every pair at least as much as every single good. | proved in the text | none | none |
| 35 | Positive additive agents have a Pareto optimal allocation that is 1/n-EFX; constant factors hold when the number of different valuations is fixed. | proved in the text | none | none |
| 36 | In a random model with enough very valuable goods and many regular goods, an EFX and Pareto optimal allocation exists with high probability, also where envy-freeness fails. | proved in the text | none | none |
| 37 | For additive k-demand agents with their own caps, the exact EFX factor that can be reached at an allocation of largest weighted total value; for equal caps and enough goods it is min(1, k/((k-1) rho)), with rho the largest ratio of two weights. | proved in the text | none | none |
| 38 | For positive additive agents and m = n+3 an EFX and Pareto optimal allocation exists when at least n-1 agents can be matched to different favorite goods. | proved in the text and the notes | Notes 38.1 to 38.9, and Note 17.8 | none |
| 39 | With k exceptional goods, and every other good worth to each agent at most theta/n of all the others, there is a Pareto optimal allocation that is alpha-EFX with alpha = 1/(k + max(1, theta/(1-theta)) + 1). | proved in the text | none | none |
| 40 | If the agents agree on the regular goods within a factor R and each has at most one exceptional good, there is a Pareto optimal allocation that is 1/(1+14R^3)-EFX. | proved in the text | none | none |
| 41 | An EFX and Pareto optimal allocation exists for strictly monotone agents when, for every two of them, the values of the bundles on which they disagree satisfy a separation condition. | proved in the text | none | none |
| 42 | Five additive pair-demand agents have a complete EFX allocation, for any number of goods, if each of four of them has at most one good worth more than her worst pair; the fifth is unrestricted. | proved in the text and the notes | Notes 42.1 to 42.10 and 29.4 | none |
| 43 | If every good is worth to each agent at most theta times her proportional share, the exact factor for EFX, and for envy-freeness, under fractional Pareto optimality is max(0, 1-theta+theta/n)/(1+theta/n), together with exact EF1. | proved in the text | none | `finite_controls.py`: the arithmetic of the formula |
| 44 | Two positive additive agents and rules that always return an EFX and Pareto optimal allocation: for m >= 3 the best share secured to a truthful agent is 1/2 without and 3/4 with randomization. | proved in the text | none | `finite_controls.py`: one example |
| 45 | When the relative values of the agents differ by at most a factor R, the exact share of own envy-freeness that goes with fairness at market prices and Pareto optimality is min(1, 1/(R beta)), for a divisible cake; the corresponding statement with EF1 holds for indivisible goods. | proved in the text | none | none |
| 46 | For a fixed number of additive agents and a fixed cap K, EFX allocations are decided, counted and listed in polynomial time, with exponent Kn + n^2 max(0, K-2). | proved in the text | none | `o46_k_demand_exact.py`: the count on fifty small cases, compared with full enumeration |
| 47 | Two valuations for each agent: an allocation that is EF1 for both always exists exactly when n <= 2, or m <= n, or n = 3 and m = 4. Otherwise no positive factor is possible in general. More than two valuations are also treated. | proved in the text | none | `replicate_O47_first_surplus.py`: the examples with n = 4, 5, 6 and m = n+1 |
| 48 | With d additive valuations for each agent, a fractionally Pareto optimal allocation is found in polynomial time in which each agent, given one set of at most d further goods, has her proportional share in all d valuations; d is sharp for every n > d. | proved in the text | none | none |
| 49 | A complete EFX allocation exists when one agent is arbitrary and all others respect a common ranking of bundles at one cutoff value. With two arbitrary agents this fails in general. | proved in the text and the notes | Note 49.1 | none |
| 50 | Agents who value a bundle at the sum of its k best goods, each with two nonnegative values of her own: a complete EFX allocation is found in polynomial time, for any number of agents and goods. | proved in the text | none | `o50_bivalued_cap.py`: 640 instances, each checked for EFX |

The earlier results that a chapter uses are cited in its text.
