# Changes

The numbers in the entry of each version are those of that version.

## Version 1.4, 29 December 2026

Added:

- Part III, `paper/efx_part3_pair_demand_frontiers_complexity.pdf`, with the title of the record. Its chapters:
  - Chapter 1: Known agents and agents whose values are unknown: one division into bundles that stays EFX for the n known agents whichever k bundles the others take. Status: proved. The case k = 1 was public before (Dugongue, 14 December 2026; Nara3544, 15 December 2026).
  - Chapter 2: One agent envy-free, the other EFX. Status: proved.
  - Chapter 3: Deciding whether a fair allocation is Pareto optimal. Status: proved.
  - Chapter 4: EFX together with fractional Pareto optimality. Status: proved.
  - Chapter 5: Allocations that are EFX for every valuation with given rankings. Status: proved.
  - Chapter 6: Lotteries over complete EFX allocations. Status: proved.
  - Chapter 7: Loss of value when a partial EFX allocation is completed. Status: (a) conditional on Theorem 9(i) and Lemma A.8(i) of Bu, He, Jin and Tao; (b) and (c) rest on a verified computation; (d) proved.
  - Chapter 8: Two agents: incentives. Status: proved.
  - Chapter 9: Three additive agents and one agent with a monotone valuation. Status: (a), (b) proved, given results of the preprint of Li (2026); (c) conditional on the lemmas of Bu, He, Jin and Tao that are listed in the chapter.
  - Chapter 10: EFX and Pareto optimality at once. Status: proved.
  - Chapter 11: Four pair-demand agents. Status: proved.
  - Chapter 12: Copies of the goods. Status: proved.
  - Chapter 13: Improving an EFX allocation to a Pareto optimal one. Status: proved.
  - Chapter 14: Pair-demand agents, any number. Status: proved.
  - Chapter 15: At most two positive values for each agent. Status: proved; an independent proof of a result made public earlier the same day by Davidiuk and Ignatiev.
- For Chapter 15: existence of an EFX and Pareto optimal allocation when every agent has at most two positive values, and a polynomial-time algorithm that finds it (for m >= n: O(n^3 m^2 + n^2 m^2 log m) exact operations on numbers of O(b + log m) bits, where b is the largest bit length of a value). This is an independent proof of a result made public earlier the same day by Davidiuk and Ignatiev (https://github.com/VladimirDav/efx-po-personalized), whose paper also gives a polynomial-time algorithm.
- The folder `code/part3/` with the programs and saved outputs of Part III.

Changed:

- The title of the record is now that of Part III. Parts I and II keep their titles, and the repository keeps its name.
- In Parts I and II, the supplement to Part II, the README and the description of the record, the sentence that existence for four additive agents without a restriction is open is replaced by a statement on the preprint of Bu, He, Jin and Tao (arXiv:2612.45371) of 28 December 2026. The preprint is added to the reference lists of Parts I and II.
- Part II, Chapters II.4 and II.9, and the supplement to Part II: credits to earlier public work were added, on small goods (AFTD Project; Markakis and Santorinaios 2023; Nara3544; Dugongue; Li, hexagon:2612.11073v1) and on a common cheapest type (Dugongue), with no statement or proof changed.
- Parts I and II have a paragraph "Changes from version 1.3". The supplement to Part I has a new version line only.

No statement, proof or number of Part I or Part II changed.

## Version 1.3, 28 December 2026

Added:

- Part II, `paper/efx_part2_structural_seeded_computational.pdf`, with the title of the record. Its chapters:
  - Chapter 1: Four agents, any number of goods: few low values, equal dominant goods, pivot goods. Status: argument.
  - Chapter 2: Four agents, one agent whose largest value is at most the sum of her three smallest values (at most eleven goods); a common ranking (at most twelve goods); agreeing signed comparisons. Status: Theorem II.2.12 computer-assisted (recorded answers of one solver, no proof object); the others argument.
  - Chapter 3: Completion with the given bundles left in place: exact criteria and complexity. Status: argument.
  - Chapter 4: Completion with enough common least-valued goods. Status: argument.
  - Chapter 5: A common favorite good and personal central goods, one agent unrestricted. Status: argument.
  - Chapter 6: Three agents: how much utility can be retained. Status: argument.
  - Chapter 7: A strict pattern in every failure of completion, and conditions that exclude it. Status: argument.
  - Chapter 8: Agents who agree outside a few bundles or goods; few goods left unassigned. Status: argument; one example by exact enumeration.
  - Chapter 9: One agent with an unknown valuation; three binary agents. Status: Theorem II.9.6 computer-assisted (finite certificate, recorded check); the others argument.
  - Chapter 10: Completion with required comparisons without envy. Status: argument; one example by exact enumeration.
  - Chapter 11: Two groupings of the goods, EFX under every permutation. Status: argument.
  - Chapter 12: Bundles of equal size: complexity and a sharp factor. Status: argument.
  - Chapter 13: Agents with quotas. Status: argument.
  - Chapter 14: One agent who accepts every bundle once she holds two or three goods. Status: argument.
  - Chapter 15: A normal form for counterexamples, and exclusions at it. Status: argument.
  - Chapter 16: Two monotone agents; agents with one shared valuation. Status: argument.
  - Chapter 17: The largest number of goods for completion above prescribed levels. Status: the bound of nine goods for three agents computer-assisted (recorded answers of one solver, no proof object); the others argument.
  - Chapter 18: Two agents: the EFX factor against the share of utility kept. Status: argument.
  - Chapter 19: Three additive agents: completion without loss at the factor 1/sqrt(2). Status: argument; the upper bound 474469/660018 by exact enumeration of one example.
  - Chapter 20: EFX for comparisons along a graph. Status: argument.
- Theorem II.0.1 of Part II, on one good and three thresholds, with its proof.
- The supplement to Part II, `paper/supplement_part2_proof_notes.pdf`, with the proof notes, the proof details of Chapter 17, and the further notes N1 to N41.
- The folder `code/part2/` with the programs, systems of linear conditions, recorded solver answers and saved outputs of Part II.
- In Part I, Section 9, "Results of Part II". The section on how the work was carried out is now Section 10.

Changed:

- The title of the record is now that of Part II. Part I keeps its title, and the repository keeps its name.
- In Part I, the sentences on separate checks and on Theorem 2 of Li (2026) now name Part I, because Part II was added. The first supplement has a new version line only.

No statement, proof or number of Part I changed.

## Version 1.2, 27 December 2026

Added:

- Theorem 1: a complete EFX allocation exists for four additive agents and at most eleven goods if, for one agent, the largest value of a single good is at most the sum of her two smallest values (Appendix G). It contains the first theorem of Version 1.1.
- Theorem 4: the same if, for each of three agents, the largest value of a single good is at most the sum of her three smallest values (Appendix H).
- Section 6: further necessary conditions on counterexamples in which all favorite offers are pairs (Theorems 17 and 18, Lemma 19, Proposition 20). The proof of Theorem 17 is in Appendix F, after Theorem 26. The case proofs of Theorem 18 are in a second document, `paper/supplement_two_favorites_case_proofs.pdf`.
- Section 7: completion for three agents that keeps three prescribed levels (Theorems 21, 22 and 24, Corollary 23; Appendix I).
- The program `code/verify_revision3.py` with its saved output.

Changed:

- The abstract, the introduction and the section on earlier work cover the new results, and three references are added or completed (Bouveret and Lemaitre 2016; a second note by Nara3544; Theorem 3.2 of Kumar and Roy 2025).

Numbers: Theorem 1 of Version 1.1 (one bounded ratio) is now Corollary 2 and its proof is the same, Theorem 2 (prescribed-two completion) is now Theorem 5, Theorem 3 keeps its number, the statements 4 to 14 move up by two (Lemma 4 is Lemma 6, Theorem 12 is Theorem 14), Lemma 15 is Lemma 25, Theorem 16 is Theorem 26, and Sections 6 and 7 are Sections 8 and 9. The numbers 27 to 33 belong to the new proofs in Appendices F and G.

No statement of Version 1.1 changed. No existence result of the paper uses Theorem 2 of Li (2026).

## Version 1.1, 27 December 2026

Added:

- Theorem 3: a complete EFX allocation exists for four additive agents and at most eleven goods if, for each of two agents, the largest value of a single good is at most twice the smallest plus the second smallest (proof in Appendix D, with Lemma 15).
- Section 5: further necessary conditions on counterexamples with eleven goods (Propositions 8 and 9, Corollaries 10 and 11, Theorem 12, Propositions 13 and 14). Theorem 12 is computer-assisted (Appendix E).
- Appendix F: a restriction on threshold graphs with matching number one (Theorem 16).
- Programs: `code/verify_wider_scope.py` and the folder `code/ratio3_chamber/`, with a certificate for the computation of Theorem 12 that is checked without the solver Z3.

Changed:

- The title, which was "Complete EFX for Four Additive Agents and Eleven Goods with One Bounded-Ratio Valuation". The abstract, the introduction and the section on earlier work now cover the new results. Results of Kumar and Roy, of Fakhry and of Correia are added to the earlier work; the first gives existence for two restricted agents and eleven goods under a stronger condition than that of Theorem 3. The repository and the file names are the same.
- The sections on earlier work and on how the work was carried out are now Sections 6 and 7 (they were Sections 5 and 6).

No statement of Version 1.0 changed, except that Corollary 7 (Corollary 6 in Version 1.0) now names its assumption of a positive generic eleven-good counterexample for both of its claims. Appendices A, B and C are the same.

Numbers: Theorems 1 and 2 keep their numbers; the new theorem on two rows is Theorem 3, and the lemmas, proposition and corollary of Sections 3 and 4 move up by one.

Checks: the new proofs were checked separately, which led to a proof of Theorem 3 for at most ten goods that uses no earlier computer-based result, to one case added in the proof of Theorem 16, to reasons and hypotheses written out, and to the certificate; no statement was strengthened. In `generate_cegar.py` and `verify_learned.py` one comment line at the head was removed and no code was changed, and in `result.json` the hash of `generate_cegar.py` and the name of the checking program were corrected accordingly.

## Version 1.0, 27 December 2026

Initial version.
