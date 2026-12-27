# Complete EFX for Four Additive Agents and Eleven Goods with One Bounded-Ratio Valuation

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.0, 27 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25699327 (all versions). Version 1.0: https://doi.org/10.5281/zenodo.25699328

Every instance with four additive agents and at most eleven indivisible goods admits a complete allocation that is envy-free up to any good, including zero-valued goods, provided at least one agent values all goods within a factor of two of one another (or values all goods at zero). No restriction is imposed on the other three valuations. A separate result establishes that every partial EFX allocation of at most nine goods among three additive agents, with all three bundles nonempty, has a complete EFX allocation preserving the utilities of any prescribed two agents. This is different from ordinary EFX existence and does not assert Pareto preservation of all three. Combining it with Li's favorite-offer framework eliminates every favorite-offer cardinality in the stated four-agent class. We also derive rank restrictions for hypothetical counterexamples without the ratio assumption. The new eleven-good step and the prescribed-two completion theorem have analytical proofs; supplementary exact computations corroborate two local branches but are not premises of those proofs. The four-agent theorem uses structural results of Li (2026), which are at present in a preprint that has not been refereed. Unrestricted four-agent EFX remains open.

In plain words: indivisible goods are divided among four agents whose values add up over goods. The division is EFX if no agent envies another agent's bundle once any single good is removed from it. Whether such a division of all goods always exists for four agents is not known. We prove that it exists for at most eleven goods when one of the four agents, whichever it is, values no good at more than twice another good.

## Contents

- `paper/`: the text (`complete_efx_four_agents_eleven_goods_one_bounded_ratio.pdf`) and its LaTeX source, one file with the reference list inside.
- `PROOF_MAP.md`: which step of the proofs uses which earlier result, and in which section or appendix it is carried out.
- `code/`: three programs with exact computations, their input data and their saved outputs. See its README.

To rebuild the PDF, run `pdflatex` three times on the `.tex` file in `paper/`.

## Results and their status

1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if one agent values all goods within a factor of two of one another, or values all goods at zero (Theorem 1). *Proved in the text, given structural results of Li (2026) and results of Chaudhury, Garg and Mehlhorn (2024). For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
2. For three nonnegative additive agents and at most nine goods, every partial EFX allocation with three nonempty bundles has a complete EFX allocation in which two agents chosen in advance have at least their old utilities (Theorem 2). *Proved in the text, given results of Chaudhury, Garg and Mehlhorn (2024).*
3. In a hypothetical counterexample to Theorem 1 with eleven goods, every favorite offer of an agent other than the one with the bounded ratio has two goods (Lemma 3). *Proved in the text, given results of Li (2026).*
4. Necessary conditions, without the bounded ratio, on any counterexample with four agents, eleven goods and positive generic values (Lemma 4, Proposition 5, Corollary 6). *Proved in the text, given Theorem 2 and results of Li (2026).*

No step of the proofs of Theorems 1 and 2 uses a computation. The programs in `code/` corroborate two sub-branches of the proof of Theorem 2.

## Limits

We do not prove the eleven-good case without the condition on one agent. Theorem 1, Lemmas 3 and 4, Proposition 5 and Corollary 6 depend on structural results of Li (2026, arXiv:2612.36871v1), which are at present in a preprint and have not been refereed. We do not claim that the factor two is the best possible. Theorem 2 keeps the utilities of two agents, not of all three and not their bundles. No proof has been formally verified.

## How to check

The proofs are in the paper; `PROOF_MAP.md` shows their order. To run the computations on Linux, with Python 3.10 or later and the Z3 library `libz3.so.4`:

```
cd code
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
```

The output should agree with the three `.log` files in the same folder. `code/README.md` says what to change on Windows.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. The proofs were then checked separately, part by part, and each part was also tested by exact computation: every case of Appendices B and C by a solver for linear arithmetic over the rationals, those of Appendix C also on random exact instances, and Theorem 2 by exhaustive enumeration for up to eight goods with small integer values and by sampling at nine goods. This led to one correction in the proof of Theorem 2 (the last step of the case with bundle sizes three, two and three), to an argument for at most ten goods that uses Appendix B in place of an earlier computer-based result, and to short steps written out in the three appendices; no statement changed, except that Lemma 4 and Corollary 6 now name their assumption of positive generic values. There is no formal proof verification. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in the paper.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Complete EFX for Four Additive Agents and Eleven Goods with One Bounded-Ratio Valuation.* Version 1.0, 27 December 2026. Zenodo. https://doi.org/10.5281/zenodo.25699327 (all versions); https://github.com/tatashbar/efx-four-agents-eleven-goods-one-bounded-ratio. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
