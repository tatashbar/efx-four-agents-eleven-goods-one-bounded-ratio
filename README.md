# Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.1, 27 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25699327 (all versions); https://doi.org/10.5281/zenodo.25701748 (Version 1.1); https://doi.org/10.5281/zenodo.25699328 (Version 1.0)

Every instance with four additive agents and at most eleven indivisible goods admits a complete allocation that is envy-free up to any good (EFX), including zero-valued goods, provided at least one agent values all goods within a factor of two of one another (or values all goods at zero). No restriction is imposed on the other three valuations. We also establish a second sufficient condition: at least two agents have a largest single-good value of at most twice their smallest plus their second smallest, and the other two are unrestricted. The condition holds whenever the ratio of the largest to the smallest value is at most three, and it also allows one good to be worth much less than all the others. For two restricted agents and eleven goods, Kumar and Roy (2025) give existence under a stronger condition. A separate result establishes that every partial EFX allocation of at most nine goods among three additive agents, with all three bundles nonempty, has a complete EFX allocation preserving the utilities of any prescribed two agents. We also derive further results for four agents and eleven goods; they are necessary conditions on counterexamples, not existence results. One of them, for the case of one agent with ratio at most three, is a computer-assisted exclusion (exact linear arithmetic, decided by the solver Z3) of one selected chamber of configurations. The two existence theorems and the prescribed-two completion have analytical proofs. The two existence theorems use structural results of Li (2026), which are at present in a preprint that has not been refereed. Unrestricted four-agent EFX remains open. The paper has not yet been peer reviewed.

In plain words: indivisible goods are divided among four agents whose values add up over goods. The division is EFX if no agent envies another agent's bundle once any single good is removed from it. Whether such a division of all goods always exists for four agents is not known. We prove that it exists for at most eleven goods in two cases: when one of the four agents, whichever it is, values no good at more than twice another good; and when two of the four agents each value no good at more than twice their least valuable good plus their second least valuable good. For two restricted agents and eleven goods, Kumar and Roy (2025) give existence under a stronger condition.

## Contents

- `paper/`: the text (`complete_efx_four_agents_eleven_goods_one_bounded_ratio.pdf`) and its LaTeX source, one file with the reference list inside.
- `PROOF_MAP.md`: which step of the proofs uses which earlier result, and in which section or appendix it is carried out.
- `CHANGES.md`: what each version added.
- `code/`: the programs with exact computations, their input data and their saved outputs. The folder `code/ratio3_chamber/` holds the computation on which Theorem 12 rests. See its README.

To rebuild the PDF, run `pdflatex` three times on the `.tex` file in `paper/`.

## Results and their status

1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if one agent values all goods within a factor of two of one another, or values all goods at zero (Theorem 1). *Proved in the text, given structural results of Li (2026) and results of Chaudhury, Garg and Mehlhorn (2024). For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
2. For three nonnegative additive agents and at most nine goods, every partial EFX allocation with three nonempty bundles has a complete EFX allocation in which two agents chosen in advance have at least their old utilities (Theorem 2). *Proved in the text, given results of Chaudhury, Garg and Mehlhorn (2024).*
3. In a hypothetical counterexample to Theorem 1 with eleven goods, every favorite offer of an agent other than the one with the bounded ratio has two goods (Lemma 4). *Proved in the text, given results of Li (2026).*
4. Necessary conditions, without the bounded ratio, on any counterexample with four agents, eleven goods and positive generic values (Lemma 5, Proposition 6, Corollary 7). *Proved in the text, given Theorem 2 and results of Li (2026).*
5. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for each of two agents, the largest value of a single good is at most twice the smallest plus the second smallest (Theorem 3, with Lemma 15). This holds in particular when both agents have ratio at most three, and it allows one good of very low value. Kumar and Roy (2025, arXiv:2507.09600v1, Theorem 3.3) give existence for two restricted agents and eleven goods under a stronger condition, with arbitrary monotone valuations for the other two agents. *Proved in the text, given structural results of Li (2026): his Sections 2 to 5 and 7.1 with Appendices A and B. For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
6. Necessary conditions on any counterexample with four agents, eleven goods and positive generic values: no partial EFX allocation gives two agents the values of their favorite offers at once; the goods outside a favorite offer can be packed into few bundles of low value; no five of these goods have all pairs above the threshold of the offer; and if just one agent satisfies the condition of result 5, she is the bystander in every extremal witness of the other agents (Propositions 8 and 9, Corollaries 10 and 11). *Proved in the text, given results of Li (2026); Corollary 11 uses Lemma 15.*
7. If one agent has ratio at most three, then for each of the other three agents as chooser, in a positive generic counterexample with eleven goods the envied bundle of every extremal witness is a single good, the same for all three of them (Theorem 12). *Computer-assisted, and dependent on Lemma 15 through Corollary 11: the case of a favorite offer of three goods and an envied bundle of two goods is excluded by one exact computation with a solver, for which a certificate is supplied that can be checked without that solver. This does not prove existence for one agent of ratio at most three.*
8. For the configuration that Theorem 12 leaves, conditions on the values and the intersections of the favorite offers (Propositions 13 and 14). *Proved in the text for that configuration; as statements about every counterexample with one agent of ratio at most three they rest on the computation of Theorem 12.*
9. If all favorite offers are pairs, all agents have the same favorite good, and each of the four threshold graphs has matching number exactly one, then in a positive generic counterexample with eleven goods all four graphs are stars, with two centers, each shared by two agents (Theorem 16). *Proved in the text, given results of Li (2026).*

The existence results are analytical: no step of the proofs of Theorems 1, 2 and 3 uses a computation. The exclusion of the chamber with |S| = 3 and |T| = 2 (Theorem 12) is computer-assisted, and Propositions 13 and 14 use it. The other structural restrictions are analytical. The other programs in `code/` corroborate two sub-branches of the proof of Theorem 2 and give examples.

## Limits

Unrestricted four-agent EFX remains open, and we do not prove the eleven-good case without one of the two conditions; in particular we do not prove it for one agent of ratio at most three and three arbitrary agents. All results except Theorem 2 depend on structural results of Li (2026, arXiv:2612.36871v1), which are at present in a preprint and have not been refereed. We do not claim that the factor two, or the condition of Theorem 3, is the best possible. Theorem 2 keeps the utilities of two agents, not of all three and not their bundles. The results 4 and 6 to 9 are necessary conditions on counterexamples, not existence results. Theorem 12 excludes one selected chamber only, and it depends on the correctness of the programs in `code/ratio3_chamber/`. No proof has been formally verified.

## How to check

The proofs are in the paper; `PROOF_MAP.md` shows their order. To run the computations on Linux, with Python 3.10 or later and the Z3 library `libz3.so.4`:

```
cd code
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
python3 verify_wider_scope.py
cd ratio3_chamber
python3 verify_learned.py
python3 replay_final.py
```

The output of the first four should agree with the `.log` files in `code/`. `verify_learned.py` must end with `Frozen formula byte equality: PASS`, and `replay_final.py` must report `unsat`. `verify_examples.py`, `verify_wider_scope.py` and `verify_learned.py` need only the standard library and run on any system. `code/README.md` says what to change on Windows, how to run the last computation with the z3 Python package on any system (`replay_final_z3py.py`), and how to check the certificate, which does not need Z3.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. The proofs were then checked separately, part by part, and each part was also tested by exact computation: every case of Appendices B and C by a solver for linear arithmetic over the rationals, those of Appendix C also on random exact instances, and Theorem 2 by exhaustive enumeration for up to eight goods with small integer values and by sampling at nine goods. This led to one correction in the proof of Theorem 2 (the last step of the case with bundle sizes three, two and three), to an argument for at most ten goods that uses Appendix B in place of an earlier computer-based result, and to short steps written out in the three appendices; no statement changed, except that Lemma 5 and Corollary 7 now name their assumption of positive generic values. For Version 1.1, Theorem 3, the further restrictions on counterexamples in Section 5 and Appendix F, and the computer-assisted exclusion in Appendix E were obtained with Astra 6.3 under the author's direction. Their proofs were checked separately with Claude Fable 5.2 and Claude Opus 5.6, and the programs were run again. This check led to a proof of Theorem 3 for at most ten goods that uses no earlier computer-based result, to one case added in the proof of Theorem 16, to reasons and hypotheses written out, and to a certificate for the computation of Theorem 12 that does not rely on the solver; no statement was strengthened. There is no formal proof verification. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in the paper.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations.* Version 1.1, 27 December 2026. Zenodo. https://doi.org/10.5281/zenodo.25699327 (all versions); https://github.com/tatashbar/efx-four-agents-eleven-goods-one-bounded-ratio. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
