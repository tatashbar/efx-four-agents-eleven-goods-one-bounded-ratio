# Map of the proofs

This file shows which step of the paper uses which earlier result, and where the step is carried out. The numbers are those of the paper, Version 1.2, and `CHANGES.md` says which numbers moved. The paper itself contains the full statements and proofs.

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
