# Complete Envy-Freeness up to Any Good: Structural Existence, Seeded Completion, and Computational Boundaries

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.3, 28 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25699327 (all versions); https://doi.org/10.5281/zenodo.25737609 (Version 1.3); https://doi.org/10.5281/zenodo.25705494 (Version 1.2); https://doi.org/10.5281/zenodo.25701748 (Version 1.1); https://doi.org/10.5281/zenodo.25699328 (Version 1.0)

This record has two parts and two supplements. Part I is "Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations". Part II has the title of the record. Version 1.3 adds Part II.

**Part I.** A complete allocation is envy-free up to any good (EFX) if no agent envies another agent's bundle once any single good, including one she values at zero, is removed. For an agent, let s_1 <= s_2 <= ... be her values of single goods and s_max the largest. For four additive agents and at most eleven indivisible goods, a complete EFX allocation exists if (i) one agent has s_max <= s_1 + s_2, or (ii) two agents have s_max <= 2 s_1 + s_2, or (iii) three agents have s_max <= s_1 + s_2 + s_3; the other agents are unrestricted. Condition (i) holds when the agent's values are within a factor of two. For eleven goods, Kumar and Roy (2025) give existence when two or three agents satisfy a condition that for additive agents implies the one in (i), with arbitrary monotone valuations for the others. Also, a partial EFX allocation of at most nine goods among three agents with nonempty bundles can be completed so that two agents chosen in advance keep their utilities; all three can keep prescribed levels when enough disjoint pairs of goods are worth more. Further results are necessary conditions on counterexamples with eleven goods, not existence results; one is computer-assisted, and another has its case proofs in a supplement. These existence theorems use structural results of Li (2026), an unrefereed preprint.

**Part II.** For four additive agents and at most eleven goods, a complete EFX allocation exists if the largest value of a single good to one agent is at most the sum of her three smallest values; the other three agents are unrestricted. This proof is computer-assisted: it rests on recorded solver answers. It contains the existence theorems of Part I, whose proofs use no solver. For any number of goods, existence is given when one or two agents have few low values, a few equal dominant goods, or comparisons that agree with those of another agent. A second group of results starts from a given partial EFX allocation and asks when it can be completed without loss of utility: sharp bounds on the number of goods, exact limits for retained utility, priorities, quotas and comparisons along a graph, and completion at the factor 1/sqrt(2) for three additive agents. The bound of nine goods for three agents with different favorite goods and a result on three binary valuations and one unknown valuation are computer-assisted. A third group concerns computation: it is strongly NP-complete to decide whether a partial allocation can be completed with its bundles left in place, and whether an EFX allocation with bundles of equal size exists.

Unrestricted four-agent EFX remains open. The text is not yet peer reviewed.

## Contents

- `paper/`: four texts, each as a PDF and as one LaTeX file with its reference list inside.
  - Part I: `complete_efx_four_agents_eleven_goods_one_bounded_ratio.pdf`.
  - Part II: `efx_part2_structural_seeded_computational.pdf`. The numbers of its statements have the prefix II.
  - Supplement to Part I: `supplement_two_favorites_case_proofs.pdf`, the case proofs of one result, Theorem 18.
  - Supplement to Part II: `supplement_part2_proof_notes.pdf`, the longer proof notes of Chapters 1 to 6, 9, 11 and 12, the proof details of Chapter 17, and forty-one further proof notes, N1 to N41, for Chapters 1, 2, 5 and 17.
- `PROOF_MAP.md`: for Part I, which step of the proofs uses which earlier result, and where it is carried out; for Part II, where the proof of each chapter is and its status.
- `CHANGES.md`: what each version added.
- `code/`: the programs with exact computations, their input data and their saved outputs. The folder `code/ratio3_chamber/` holds the computation on which Theorem 14 rests, and the folder `code/part2/` holds the files for Part II. Each has a README.

To rebuild a PDF, run `pdflatex` three times on its `.tex` file in `paper/`.

## Results of Part II and their status

The main statement for eleven goods is Theorem II.2.12: four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for at least one agent, the largest value of a single good is at most the sum of her three smallest values. *Computer-assisted.* It contains Theorems 1, 3 and 4 and Corollary 2 of Part I. Its proof rests on recorded answers of one solver, Z3, without a proof object, and uses Theorem 2 of Li (2026) for at most ten goods. Its case notes are in the supplement to Part II. The statements of Part I about a hypothetical counterexample (Lemma 6, Corollary 13, Theorem 14, Propositions 15 and 16) stay true and are used in that proof.

| Chapter | Subject | Statements | Status |
| --- | --- | --- | --- |
| 1 | Four agents, any number of goods: few low values, equal dominant goods, pivot goods | II.1.3 to II.1.9 | argument |
| 2 | Four agents, one agent whose largest value is at most the sum of her three smallest values (at most eleven goods); a common ranking (at most twelve goods); agreeing signed comparisons | II.2.2 to II.2.18, among them II.2.12, II.2.14, II.2.15 | Theorem II.2.12 computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 3 | Completion with the given bundles left in place: exact criteria and complexity | II.3.1 to II.3.4 | argument |
| 4 | Completion with enough common least-valued goods | II.4.1 to II.4.4 | argument |
| 5 | A common favorite good and personal central goods, one agent unrestricted | II.5.1, II.5.2 | argument |
| 6 | Three agents: how much utility can be retained | II.6.1, II.6.2 | argument |
| 7 | A strict pattern in every failure of completion, and conditions that exclude it | II.7.1 to II.7.6 | argument |
| 8 | Agents who agree outside a few bundles or goods; few goods left unassigned | II.8.1 to II.8.3 | argument; one example by exact enumeration |
| 9 | One agent with an unknown valuation; three binary agents | II.9.1 to II.9.6 | Theorem II.9.6 computer-assisted (finite certificate, recorded check); the others argument |
| 10 | Completion with required comparisons without envy | II.10.1, II.10.2 | argument; one example by exact enumeration |
| 11 | Two groupings of the goods, EFX under every permutation | II.11.1, II.11.2 | argument |
| 12 | Bundles of equal size: complexity and a sharp factor | II.12.1, II.12.2 | argument |
| 13 | Agents with quotas | II.13.1, II.13.2 | argument |
| 14 | One agent who accepts every bundle once she holds two or three goods | II.14.2 to II.14.4 | argument |
| 15 | A normal form for counterexamples, and exclusions at it | II.15.1 to II.15.3 | argument |
| 16 | Two monotone agents; agents with one shared valuation | II.16.2 to II.16.4 | argument |
| 17 | The largest number of goods for completion above prescribed levels | II.17.1 to II.17.4 | the bound of nine goods for three agents computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 18 | Two agents: the EFX factor against the share of utility kept | II.18.1 | argument |
| 19 | Three additive agents: completion without loss at the factor 1/sqrt(2) | II.19.1 | argument; the upper bound 474469/660018 by exact enumeration of one example |
| 20 | EFX for comparisons along a graph | II.20.1, II.20.2 | argument |

"Argument" means a proof without a computation, in Part II or its supplement.

## Results of Part I and their status

The results of Part I are of three kinds.

- Proved in the paper by hand arguments: the existence results for four agents (Theorems 1, 3 and 4, Corollary 2), the completion theorems for three agents (Theorems 5, 21, 22 and 24), and the necessary conditions on counterexamples other than those named in the next two items.
- Computer-assisted: Theorem 14, with a certificate that is supplied. Propositions 15 and 16 use it.
- Proved by hand arguments with the case proofs in the supplement: Theorem 18. The supplement contains nothing else.

The theorems for three agents use results of Chaudhury, Garg and Mehlhorn (2024) and nothing from Li (2026). All results for four agents use structural results of Li (2026), a preprint that has not been refereed; `PROOF_MAP.md` says which ones. No result of Part I uses Theorem 2 of Li (2026), on at most ten goods, whose proof is partly computer-assisted.

New in Version 1.2 (N1 to N5; Theorem II.2.12 of Part II now contains the existence results N1 and N2, with a computer-assisted proof):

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

The existence results are analytical: no step of the proofs of Corollary 2 and Theorems 1, 3, 4 and 5 uses a computation. The exclusion of the chamber with |S| = 3 and |T| = 2 (Theorem 14) is computer-assisted, and Propositions 15 and 16 use it. The other structural restrictions are analytical. The other programs in `code/`, outside `code/part2/`, corroborate two sub-branches of the proof of Theorem 5 and give examples.

## Limits

Unrestricted four-agent EFX remains open.

Part I: we do not prove the eleven-good case without one of the three conditions; in particular Part I does not prove it for one agent of ratio at most three and three arbitrary agents, which is a case of Theorem II.2.12. All its results except Theorems 5, 21, 22 and 24 depend on structural results of Li (2026, arXiv:2612.36871v1), which are at present in a preprint and have not been refereed. We do not claim that any of the three conditions is the best possible. Theorem 5 keeps the utilities of two agents, not of all three and not their bundles. The results 4, 6 to 9, N3 and N4 are necessary conditions on counterexamples, not existence results. Theorem 14 excludes one selected chamber only, and it depends on the correctness of the programs in `code/ratio3_chamber/`. No proof has been formally verified.

Part II: its proofs did not have the separate readings that the proofs of Part I had. All its results on four agents, and several on three, use structural results of Li (2026). The computer-assisted statements of Chapters 2 and 17 rest on recorded answers that were not computed again for this version. They are the answers of one solver, Z3 4.13.3.0; no proof object and no answer of a second solver exists for them. Several obstructions in Part II concern a method, or a property stronger than EFX; none of them is a counterexample to EFX for additive agents.

## How to check

The proofs are in `paper/`; `PROOF_MAP.md` shows their order. To run the computations of Part I on Linux, with Python 3.10 or later and the Z3 library `libz3.so.4`:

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

The short programs of Part II need only Python and run on any system in a few seconds:

```
cd code/part2
python3 r02_signed_pattern_separator.py
python3 r08_personal_uplift_exact.py
python3 r10_base_exact.py
python3 r11_two_grouping_consensus.py
python3 r19_upper_exact.py
cd r17
python3 check_all_small_fixtures.py
python3 check_m10_fixtures.py
```

They were run again for this version, and their outputs agree with the `.log` files. `code/part2/README.md` says how to write the linear systems of Chapter 2 again, how to give them to a solver, and how to check the certificate of Chapter 9, which needs Node.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. The proofs of Part I were then checked separately, part by part, and each part was also tested by exact computation: every case of Appendices B and C by a solver for linear arithmetic over the rationals, those of Appendix C also on random exact instances, and Theorem 5 by exhaustive enumeration for up to eight goods with small integer values and by sampling at nine goods. This led to one correction in the proof of Theorem 5 (the last step of the case with bundle sizes three, two and three), to an argument for at most ten goods that uses Appendix B in place of an earlier computer-based result, and to short steps written out in the three appendices; no statement changed, except that Lemma 7 and Corollary 9 now name their assumption of positive generic values. For Version 1.1, Theorem 3, the further restrictions on counterexamples in Section 5 and Appendix F, and the computer-assisted exclusion in Appendix E were obtained with Astra 6.3 under the author's direction. Their proofs were checked separately with Claude Fable 5.2 and Claude Opus 5.6, and the programs were run again. This check led to a proof of Theorem 3 for at most ten goods that uses no earlier computer-based result, to one case added in the proof of Theorem 26, to reasons and hypotheses written out, and to a certificate for the computation of Theorem 14 that does not rely on the solver; no statement was strengthened. For Version 1.2, Theorems 1 and 4, Sections 6 and 7 and the supplement were obtained in the same way, under the author's direction. The proofs of Theorems 1 and 4 include the case of at most ten goods and do not use an earlier computer-based result. The proof of Theorem 17 is printed in full in Appendix F, Proposition 20 is derived from Corollary 23, and the case proofs of Theorem 18 are in the supplement. For Version 1.3, Part II and its supplement were obtained with the same systems, under the author's direction. The separate checks described here are checks of the proofs of Part I: Theorems 1, 3, 4 and 5, Corollary 2, and the results of Sections 3 to 7 with their appendices. There is no formal proof verification. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in each part.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Complete Envy-Freeness up to Any Good: Structural Existence, Seeded Completion, and Computational Boundaries.* Version 1.3, 28 December 2026. Zenodo. https://doi.org/10.5281/zenodo.25699327 (all versions); https://github.com/tatashbar/efx-four-agents-eleven-goods-one-bounded-ratio. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
