# Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.2, 27 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25699327 (all versions); https://doi.org/10.5281/zenodo.25705494 (Version 1.2); https://doi.org/10.5281/zenodo.25701748 (Version 1.1); https://doi.org/10.5281/zenodo.25699328 (Version 1.0)

A complete allocation is envy-free up to any good (EFX) if no agent envies another agent's bundle once any single good, including one she values at zero, is removed. For an agent, let s_1 <= s_2 <= ... be her values of single goods and s_max the largest. For four additive agents and at most eleven indivisible goods, a complete EFX allocation exists if (i) one agent has s_max <= s_1 + s_2, or (ii) two agents have s_max <= 2 s_1 + s_2, or (iii) three agents have s_max <= s_1 + s_2 + s_3; the other agents are unrestricted. Condition (i) holds when the agent's values are within a factor of two. For eleven goods, Kumar and Roy (2025) give existence when two or three agents satisfy a condition that for additive agents implies the one in (i), with arbitrary monotone valuations for the others. Also, a partial EFX allocation of at most nine goods among three agents with nonempty bundles can be completed so that two agents chosen in advance keep their utilities; all three can keep prescribed levels when enough disjoint pairs of goods are worth more. Further results are necessary conditions on counterexamples with eleven goods, not existence results; one is computer-assisted, and another has its case proofs in a supplement. The existence theorems use structural results of Li (2026), an unrefereed preprint. Unrestricted four-agent EFX remains open. The paper is not yet peer reviewed.

In plain words: indivisible goods are divided among four agents whose values add up over goods. The division is EFX if no agent envies another agent's bundle once any single good is removed from it. Whether such a division of all goods always exists for four agents is not known. We prove that it exists for at most eleven goods in three cases: when for one of the four agents, whichever it is, any two goods are together worth at least as much as any single good; when two of the four agents each value no good at more than twice their least valuable good plus their second least valuable good; and when three of the four agents each value no good at more than their three least valuable goods together. For eleven goods, Kumar and Roy (2025) give existence when two or three agents satisfy a stronger condition.

## Contents

- `paper/`: the text (`complete_efx_four_agents_eleven_goods_one_bounded_ratio.pdf`) and its LaTeX source, one file with the reference list inside; and the supplement (`supplement_two_favorites_case_proofs.pdf`, with its source), which holds the case proofs of one result, Theorem 18.
- `PROOF_MAP.md`: which step of the proofs uses which earlier result, and in which section or appendix it is carried out.
- `CHANGES.md`: what each version added.
- `code/`: the programs with exact computations, their input data and their saved outputs. The folder `code/ratio3_chamber/` holds the computation on which Theorem 14 rests. See its README.

To rebuild the PDF, run `pdflatex` three times on each `.tex` file in `paper/`.

## Results and their status

The results are of three kinds.

- Proved in the paper by hand arguments: the existence results for four agents (Theorems 1, 3 and 4, Corollary 2), the completion theorems for three agents (Theorems 5, 21, 22 and 24), and the necessary conditions on counterexamples other than those named in the next two items.
- Computer-assisted: Theorem 14, with a certificate that is supplied. Propositions 15 and 16 use it.
- Proved by hand arguments with the case proofs in the supplement: Theorem 18. The supplement contains nothing else.

The theorems for three agents use results of Chaudhury, Garg and Mehlhorn (2024) and nothing from Li (2026). All results for four agents use structural results of Li (2026), a preprint that has not been refereed; `PROOF_MAP.md` says which ones. No existence result of the paper uses Theorem 2 of Li (2026), on at most ten goods, whose proof is partly computer-assisted.

New in Version 1.2 (N1 to N5):

- N1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for one agent, the largest value of a single good is at most the sum of her two smallest values (Theorem 1). Result 1 below is a special case. *Proved in Appendix G, given Theorem 5 and structural results of Li (2026), among them his Theorem 4.*
- N2. The same holds if, for each of three agents, the largest value of a single good is at most the sum of her three smallest values (Theorem 4). For eleven goods, Kumar and Roy (2025, Theorem 3.2(ii)) give existence for three restricted agents under a condition that for additive agents implies this one, with an arbitrary monotone fourth agent. *Proved in Appendix H, given structural results of Li (2026): his Sections 2 to 5 and 7.1 with Appendices A and B.*
- N3. In a positive generic counterexample with eleven goods in which all favorite offers are pairs: it is not possible that all agents have the same favorite good and all threshold graphs have matching number at most one (Theorem 17); and if two agents have one favorite good and two have another, all four favorite offers are the pair of these two goods (Theorem 18). *Theorem 17 is proved in the paper (Section 6 and Appendix F). The proof of Theorem 18 is outlined in Section 6, and its case proofs are in the supplement. Both use results of Li (2026).*
- N4. Two further restrictions on favorite pairs whose threshold graphs have large matchings (Lemma 19, Proposition 20). *Proved in the paper, given results of Li (2026); Proposition 20 follows from Corollary 23.*
- N5. Three additive agents and at most eleven goods have a complete EFX allocation in which each agent reaches a prescribed level, at least her value of any single good, if each has three disjoint pairs of goods worth more than her level. If there is already a partial EFX allocation above the levels and the values are positive and generic, two such agents suffice (Theorems 21, 22 and 24). As a consequence, in a hypothetical counterexample with four positive generic additive agents and at most thirteen goods, no favorite pair whose thresholds exceed all goods outside it leaves two agents with three disjoint pairs above their thresholds (Corollary 23 for eleven goods, and Section 7); this is not an existence result for thirteen goods. *Proved in Appendix I, given results of Chaudhury, Garg and Mehlhorn (2024); the consequence for counterexamples also uses Theorem 4 of Li (2026).*

From Version 1.1, with the present numbers:

1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if one agent values all goods within a factor of two of one another, or values all goods at zero (Corollary 2). *Proved in the text, given structural results of Li (2026) and results of Chaudhury, Garg and Mehlhorn (2024). For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
2. For three nonnegative additive agents and at most nine goods, every partial EFX allocation with three nonempty bundles has a complete EFX allocation in which two agents chosen in advance have at least their old utilities (Theorem 5). *Proved in the text, given results of Chaudhury, Garg and Mehlhorn (2024).*
3. In a hypothetical counterexample to Corollary 2 with eleven goods, every favorite offer of an agent other than the one with the bounded ratio has two goods (Lemma 6). *Proved in the text, given results of Li (2026).*
4. Necessary conditions, without the bounded ratio, on any counterexample with four agents, eleven goods and positive generic values (Lemma 7, Proposition 8, Corollary 9). *Proved in the text, given Theorem 5 and results of Li (2026).*
5. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for each of two agents, the largest value of a single good is at most twice the smallest plus the second smallest (Theorem 3, with Lemma 25). This holds in particular when both agents have ratio at most three, and it allows one good of very low value. Kumar and Roy (2025, arXiv:2507.09600v1, Theorem 3.3) give existence for two restricted agents and eleven goods under a stronger condition, with arbitrary monotone valuations for the other two agents. *Proved in the text, given structural results of Li (2026): his Sections 2 to 5 and 7.1 with Appendices A and B. For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
6. Necessary conditions on any counterexample with four agents, eleven goods and positive generic values: no partial EFX allocation gives two agents the values of their favorite offers at once; the goods outside a favorite offer can be packed into few bundles of low value; no five of these goods have all pairs above the threshold of the offer; and if just one agent satisfies the condition of result 5, she is the bystander in every extremal witness of the other agents (Propositions 10 and 11, Corollaries 12 and 13). *Proved in the text, given results of Li (2026); Corollary 13 uses Lemma 25.*
7. If one agent has ratio at most three, then for each of the other three agents as chooser, in a positive generic counterexample with eleven goods the envied bundle of every extremal witness is a single good, the same for all three of them (Theorem 14). *Computer-assisted, and dependent on Lemma 25 through Corollary 13: the case of a favorite offer of three goods and an envied bundle of two goods is excluded by one exact computation with a solver, for which a certificate is supplied that can be checked without that solver. This does not prove existence for one agent of ratio at most three.*
8. For the configuration that Theorem 14 leaves, conditions on the values and the intersections of the favorite offers (Propositions 15 and 16). *Proved in the text for that configuration; as statements about every counterexample with one agent of ratio at most three they rest on the computation of Theorem 14.*
9. If all favorite offers are pairs, all agents have the same favorite good, and each of the four threshold graphs has matching number exactly one, then in a positive generic counterexample with eleven goods all four graphs are stars, with two centers, each shared by two agents (Theorem 26). Theorem 17 excludes this case as well. *Proved in the text, given results of Li (2026).*

The existence results are analytical: no step of the proofs of Corollary 2 and Theorems 1, 3, 4 and 5 uses a computation. The exclusion of the chamber with |S| = 3 and |T| = 2 (Theorem 14) is computer-assisted, and Propositions 15 and 16 use it. The other structural restrictions are analytical. The other programs in `code/` corroborate two sub-branches of the proof of Theorem 5 and give examples.

## Limits

Unrestricted four-agent EFX remains open, and we do not prove the eleven-good case without one of the three conditions; in particular we do not prove it for one agent of ratio at most three and three arbitrary agents. All results except Theorems 5, 21, 22 and 24 depend on structural results of Li (2026, arXiv:2612.36871v1), which are at present in a preprint and have not been refereed. We do not claim that any of the three conditions is the best possible. Theorem 5 keeps the utilities of two agents, not of all three and not their bundles. The results 4, 6 to 9, N3 and N4 are necessary conditions on counterexamples, not existence results. Theorem 14 excludes one selected chamber only, and it depends on the correctness of the programs in `code/ratio3_chamber/`. No proof has been formally verified.

## How to check

The proofs are in the paper; `PROOF_MAP.md` shows their order. To run the computations on Linux, with Python 3.10 or later and the Z3 library `libz3.so.4`:

```
cd code
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
python3 verify_wider_scope.py
python3 verify_revision3.py
cd ratio3_chamber
python3 verify_learned.py
python3 replay_final.py
```

The output of the first five should agree with the `.log` files in `code/`. `verify_learned.py` must end with `Frozen formula byte equality: PASS`, and `replay_final.py` must report `unsat`. `verify_examples.py`, `verify_wider_scope.py`, `verify_revision3.py` and `verify_learned.py` need only the standard library and run on any system. `code/README.md` says what to change on Windows, how to run the last computation with the z3 Python package on any system (`replay_final_z3py.py`), and how to check the certificate, which does not need Z3.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. The proofs were then checked separately, part by part, and each part was also tested by exact computation: every case of Appendices B and C by a solver for linear arithmetic over the rationals, those of Appendix C also on random exact instances, and Theorem 5 by exhaustive enumeration for up to eight goods with small integer values and by sampling at nine goods. This led to one correction in the proof of Theorem 5 (the last step of the case with bundle sizes three, two and three), to an argument for at most ten goods that uses Appendix B in place of an earlier computer-based result, and to short steps written out in the three appendices; no statement changed, except that Lemma 7 and Corollary 9 now name their assumption of positive generic values. For Version 1.1, Theorem 3, the further restrictions on counterexamples in Section 5 and Appendix F, and the computer-assisted exclusion in Appendix E were obtained with Astra 6.3 under the author's direction. Their proofs were checked separately with Claude Fable 5.2 and Claude Opus 5.6, and the programs were run again. This check led to a proof of Theorem 3 for at most ten goods that uses no earlier computer-based result, to one case added in the proof of Theorem 26, to reasons and hypotheses written out, and to a certificate for the computation of Theorem 14 that does not rely on the solver; no statement was strengthened. For Version 1.2, Theorems 1 and 4, Sections 6 and 7 and the supplement were obtained in the same way, under the author's direction. The proofs of Theorems 1 and 4 include the case of at most ten goods and do not use an earlier computer-based result. The proof of Theorem 17 is printed in full in Appendix F, Proposition 20 is derived from Corollary 23, and the case proofs of Theorem 18 are in the supplement. There is no formal proof verification. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in the paper.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations.* Version 1.2, 27 December 2026. Zenodo. https://doi.org/10.5281/zenodo.25699327 (all versions); https://github.com/tatashbar/efx-four-agents-eleven-goods-one-bounded-ratio. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
