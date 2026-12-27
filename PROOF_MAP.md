# Map of the proofs

This file shows which step of the paper uses which earlier result, and where the step is carried out. The numbers are those of the paper, Version 1.0. The paper itself contains the full statements and proofs.

## Results taken from earlier papers

- **Chaudhury, Garg and Mehlhorn, "EFX Exists for Three Agents", arXiv:2002.05119v3.** The analysis of envy and champions for three agents (Corollary 7, Lemma 15, Observation 16 and Section 4), and the existence of a complete EFX allocation for three additive agents.
- **Li, "EFX exists for four agents along a cycle or at most ten goods", arXiv:2612.36871v1.** The structure of a favorite offer without a complete witness (Sections 2 to 5, 7.1 and 7.2 with Appendix A, among them Lemmas 4 and 5, equation (12) and the reassignment table), and Theorem 4, the complete-witness theorem, with its proof in Section 5 and Appendix B: a complete witness for a favorite offer gives a complete EFX allocation for all four agents. These parts hold for any number of goods. They are at present in a preprint that has not been refereed.

## The chain

1. **Theorem 2, prescribed-two completion (Appendix A).** Uses the three-agent analysis of Chaudhury, Garg and Mehlhorn. Their updates settle every case except one envy graph with two sources. In that graph they settle one of the three possible protected pairs; Appendix A treats the other two.
   - Section A.1: at most eight goods.
   - Section A.2: nine goods. It uses A.1 when at most seven goods are assigned, and in one step for a triple sink after one good is taken out.
   - Section A.3: the process ends, because the sum of the two protected utilities, and then the third utility, increases at every step. The same section extends the result to nonnegative values by a perturbation that keeps the starting allocation EFX.
2. **Setting for a counterexample (Section 3).** Uses Li's structural results, but not his finite calculations for ten goods. In a counterexample no favorite offer has a complete witness (Li's Theorem 4). Then a favorite offer has at least two goods and leaves at least seven goods outside it; with eleven goods it has two, three or four goods.
3. **No favorite offer with exactly seven goods outside it (Appendix B).** Uses step 2 and the bounded ratio. The two shapes of the seven goods are treated in turn. With eleven goods this excludes favorite offers of size four; the argument does not use the size of the offer.
4. **No favorite offer of size three with eleven goods (Appendix C).** Uses step 2 and the bounded ratio.
   - Section C.1: the bundle T is a single good.
   - Section C.2: T has two goods; five paragraphs, one for each way in which the first proposed reassignment can fail.
5. **Lemma 3, favorite offers have size two with eleven goods.** Uses steps 3 and 4. In every case both endpoint agents gain and the agent with the bounded ratio does not lose, which contradicts the choice of the witness in step 2.
6. **Theorem 1, four agents with one bounded ratio (Section 3).**
   - Positive generic values: step 3 leaves at least eight goods outside the offer, so there is nothing to show for nine goods or fewer. With ten goods the offer has two goods. With eleven goods step 4 excludes size three, and the offer again has two goods.
   - Theorem 2 completes the allocation of the eight or nine goods outside the offer and protects the two agents with unrestricted values; the bounded ratio takes care of the third agent; Li's Theorem 4 finishes the argument.
   - Values with ties or zeros: a limit over nearby instances.
   - An agent who values all goods at zero: existence for three agents.
7. **Lemma 4, one exposed good (Section 4).** Uses Theorem 2 and Li's Theorem 4.
8. **Proposition 5, ranks in a favorite offer (Section 4).** Uses Lemma 4 and the setting of step 2.
9. **Corollary 6 (Section 4).** Uses Proposition 5.

Lemma 4, Proposition 5 and Corollary 6 do not use the bounded ratio. Proposition 5 and Corollary 6 are statements about a hypothetical counterexample. All three assume positive generic values.

## Computations

No step above uses a computation. The programs in `code/` corroborate two sub-branches of Section A.2, both for the protected pair 2,3; `code/README.md` describes them. Li's Theorem 2 (at most ten goods, partly computer-assisted) is earlier work and is not used.
