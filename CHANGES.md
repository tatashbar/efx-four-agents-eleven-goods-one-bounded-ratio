# Changes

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
