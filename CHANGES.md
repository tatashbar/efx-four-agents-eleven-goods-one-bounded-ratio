# Changes

The numbers in the entry of each version are those of that version.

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
