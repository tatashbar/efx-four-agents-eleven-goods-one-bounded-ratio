# Computations of Part II

This folder holds the programs, the generated systems of inequalities, the recorded solver answers and the saved outputs that belong to Part II of the paper (`paper/efx_part2_structural_seeded_computational.tex`). The number at the start of a file or folder name is the number of the chapter: `r02` belongs to Chapter 2, `r17` to Chapter 17.

Every program computes and writes files or prints; none uses the network. All arithmetic is exact (integers, fractions, or linear conditions over the rational numbers).

Two kinds of files must be kept apart.

- **Run here.** The programs marked so in the tables below were run once more for this version with Python 3 on Windows. The saved output is the output of that run. Each run gave the output that had been recorded before.
- **Recorded solver answers.** The files `*_NATIVE_RESULT.json`, the file `*_RESULT.json` and the four files `r17/receipt_*.json` record answers of the solver Z3 (version 4.13.3.0). The solver was not run again for this version. The value `-1` or `unsat` means that the system has no solution. No proof object is supplied for these answers.

The computer-assisted statements of Chapters 2 and 17 rest on recorded answers of one solver, Z3 4.13.3.0. For the fifteen systems of Theorem II.2.12 no proof object and no answer of a second solver exists. For the two systems of Chapter 17 there is no second solver either: a second program wrote the same system and the same solver was run again with proofs enabled. For the larger system (`case_remaining_t2.py`) that run printed its answer, no solution, and then reached the time limit while it was writing the proof, so no proof object exists; for the smaller one a proof was written but neither kept nor verified.

Systems on which the solver stopped at its time limit show nothing, no result uses them, and their records are not included.

## Programs that need only the standard library of Python

| Program | Chapter | What it does | Result of the run here |
| --- | --- | --- | --- |
| `r02_signed_pattern_separator.py` | 2 | Builds four rows on ten goods and compares the signs of all 59049 signed sums of goods. | All signed sums are nonzero apart from the empty one, rows 1 and 2 have the same signs, rows 3 and 4 have the same signs, the two pairs differ in 13342 signs, and the four rows have four different orders. |
| `r08_personal_uplift_exact.py` | 8 | Enumerates the 2187 complete allocations of an example with three agents and seven goods. | 18 meet the required values, 16 are EFX, none does both. |
| `r10_base_exact.py` | 10 | Enumerates the 16384 complete and partial allocations of an example with three agents and seven goods. | Exactly one meets the required values, and it is the given partial allocation. |
| `r11_two_grouping_consensus.py` | 11 | Checks the two numerical examples on two groupings of the goods. | All assertions hold. |
| `r19_upper_exact.py` | 19 | Enumerates the complete allocations that keep the given values and computes the best EFX factor of each. | 13 such allocations; the largest factor is 474469/660018. |
| `r17/check_all_small_fixtures.py` | 17 | Enumerates all complete allocations of the small examples of the chapter, additive and weighted coverage. For the example with six agents it checks the given partial allocation only. | None of the enumerated allocations is EFX and meets the required values. |
| `r17/check_m10_fixtures.py` | 17 | The same for the two examples with three agents and ten goods and for the seven-good examples from which they are made. | The same. |

Each output is saved under the name of its program with the ending `.log`. To repeat a run:

```
python r10_base_exact.py
cd r17
python check_all_small_fixtures.py
```

The largest run takes a few seconds.

## Chapter 2: the folder `r02/`

The one-row theorem of Chapter 2 rests on the recorded answers for the systems below. In every system the unknowns are the values of the goods, the conditions are necessary for a counterexample in the stated configuration, and "no solution" excludes the configuration. The supplement `paper/supplement_part2_proof_notes.tex` states the configurations and derives the conditions.

| Configuration | Program that writes the system | Recorded answers (seconds) |
| --- | --- | --- |
| Four equal favorite offers of four goods | `efx_sat2_t1_exact_ge2_Ehigh_..._PREP.py` | no solution (1.64) |
| Offers of 3, 3 and 4 goods, no good common to all three, six patterns | `efx_sat3_MIXED334_ALL_PAIRS_HIGH_...` | no solution (0.22, 0.32, 0.21, 0.22, 0.23, 13.84) |
| Offers of 3, 3 and 4 goods with one common good | `efx_sat3_MIXED334_COMMON_SINGLETON_...` | no solution (31.76) |
| Offers of 3, 4 and 4 goods, no good common to all three, three patterns | `efx_sat3_MIXED344_ALL_PAIRS_HIGH_...` | no solution (0.56, 0.40, 5.19) |
| Offers of 3, 4 and 4 goods with one common good | `efx_sat3_MIXED344_COMMON_SINGLETON_...` | no solution (39.57) |
| Offers of 3, 3 and 3 goods, no good common to all three, last pattern | `efx_sat3_PURE333_ALL_PAIRS_HIGH_...` | no solution (15.48) |
| Offers of 3, 3 and 3 goods with one common good | `efx_sat3_PURE333_COMMON_SINGLETON_...` | no solution (41.02) |
| One exceptional small good, the others within ratio two | `efx_sat3_ONE_TINY_RATIO2_...` | selected offer 22.70; 3,3,4 13.23; 3,4,4 33.14 |
| Largest value at most twice the smallest plus the second | `efx_sat3_POSITIVE_SPREAD_2MIN_PLUS_SECOND_...` | selected offer 33.82; 3,3,4 17.74; 3,4,4 28.78; 3,3,3 47.38 |
| Largest value at most the smallest plus twice the second | `efx_sat3_POSITIVE_SPREAD_MIN_PLUS_2SECOND_...` | selected offer, envied case 7.29; selected offer 45.51; 3,3,4 11.15; 3,4,4 16.56 |
| Largest value at most the sum of the three smallest | `efx_sat3_POSITIVE_SPREAD_SUM_THREE_MIN_...` | selected offer 42.31; 3,3,4 20.39; 3,4,4 14.19 |

In the last four rows every listed answer is "no solution". The program that wrote the first system of the row "the smallest plus twice the second" starts from the program `efx_sat3_ONE_TINY_RATIO3_S3T2_SELECTED_ENVIED_FIXED_ARBITRARY_SUM_GENERATOR.py` in `r02/provenance/` (6079 bytes, SHA-256 `1ab00b35ccf42f5919d1858f539e81b8cd26a73bfd2b7a12819f80486d5615f9`), and it checks this sum.

The folder `generated/` holds the three systems of the last row and the two programs, made by text replacement, that write two of them. They can be made again:

```
cd r02
python efx_sat3_SUM3_STATIC_CERTIFICATES_REGENERATE.py --input-dir . --old-formula ../../ratio3_chamber/final.smt2 --output-dir new
```

Run here: the three systems and the two programs came out byte for byte as in `generated/`; the output is `regenerate.log`. To put a system to a solver, for example with the Python package `z3-solver`, read the file and ask for satisfiability.

The configuration "favorite offer of three goods, envied bundle of two goods" is the computation of Part I in `code/ratio3_chamber/`.

### The folder `r02/provenance/`

This folder holds six programs as source only. They were not run for this version, and no run of them is recorded in this folder.

Three of them write systems for offers of four goods and can give them to the solver. No theorem needs them, because Note N18 and Notes N13 to N17 of the supplement to Part II, with the first system of the table above, cover their cases.

| Program | Configuration | Note of the supplement |
| --- | --- | --- |
| `efx_sat_one_ratio3_all3_S4_overlap2_multi_chooser_14orbit_CEGAR_candidate.py` | Three offers of four goods, every two with two common goods; fourteen patterns | N27; no solver answer exists |
| `efx_sat_triangle_all_z_G3_four_orbit_native_star_CEGAR_candidate.py` | Three offers of four goods, every two with one common good; the offer of the distinguished agent has three goods; four patterns | N19, where the recorded times are stated |
| `efx_sat_triangle_all_z_G4_14orbit_native_star_shrink_CEGAR_candidate.py` | The same, with an offer of four goods of the distinguished agent; fourteen patterns | N28, where the recorded times are stated |

The other three belong to the condition "largest value at most the smallest plus twice the second". `efx_sat3_ONE_TINY_RATIO3_S3T2_ENVIED_FINAL_FILTERED_STATIC_PREP.py` is changed by `efx_sat3_ONE_TINY_RATIO3_S3T2_SELECTED_ENVIED_FIXED_ARBITRARY_SUM_STATIC_TRANSFORM.py` into `efx_sat3_ONE_TINY_RATIO3_S3T2_SELECTED_ENVIED_FIXED_ARBITRARY_SUM_GENERATOR.py`, from which the program in `r02/` for the selected offer in the envied case starts. They call no solver. They start from `generate_cegar.py` and `run.log` of the computation in `code/ratio3_chamber/`; the sum that they check is that of `generate_cegar.py` before one comment line was removed from it.

## Chapter 9: the folder `r09/`

The finite certificate for three known zero-one rows and one unknown row. `generator.js` made it, the 35 files `STAR_chunk*.txt` and `PATH_chunk*.txt` with the index `certificate_index.json` contain it, and `verify.js` with `independent_verify_core.js` checks it with a second program. `replay_result.json` is the recorded result of that check: 2097152 classes, all covered, 255790 cases checked by removing every good in turn.

These two programs need Node, which is not installed on the computer used for this version, so they were not run here. To check the certificate:

```
cd r09
node verify.js
```

## Chapter 17: the folder `r17/`

Two statements for three agents and nine goods rest on two systems of linear conditions.

| Case | Program | Size of the system | Recorded answers (seconds) |
| --- | --- | --- | --- |
| One further good in V | `case_extra_v.py` | 68330 conditions, 23916942 bytes | no solution (4.96, repeated 8.85) |
| The three remaining shapes | `case_remaining_t2.py` | 68370 conditions, 24264605 bytes | no solution (18.84, repeated 29.65) |

`independent_replay_extra_v.py` and `independent_replay_remaining_t2.py` write the same two systems with separate code, arrive at the same bytes, and call the same solver. The second of these runs gave its answer and was then stopped by the time limit while it was writing the proof. The systems are large and are not included; the programs write them:

```
python case_extra_v.py --output extra_v.smt2
python case_remaining_t2.py --output remaining_t2.smt2
```

A line `(check-sat)` must be added at the end of a file before it is given to a solver on the command line. No solver was run here. The program `case_remaining_t2.py` was run here once, without a solver: it wrote 24264605 bytes with 68370 conditions and the SHA-256 sum `09f700ef493dfb978c2c87748f08577702171ed1d19487a27860f5c9d2d772ee`, the same bytes as the input of the recorded runs. The other three programs were not run.

## Changes made to the files

Comments in some programs use working names from the time they were written; the files are kept byte for byte because recorded checksums cover them. The records name the programs by their SHA-256 sums, and some programs check these sums. In the comments "native" means "of the structure of Li's Section 7.1", "truebad" means "counterexample", "cap" means "favorite offer" and "arm" means one of the two disjoint bundles on the envy side. Three other programs were changed. The program that makes the three systems again now reads the formula of Part I directly instead of a packed copy of it, one word was removed from the first comment of `r02_signed_pattern_separator.py`, and two comment lines were removed from `r09/generator.js`. From the records, fields that only describe how the work was organized were removed; the answers, times, sizes and sums are unchanged.
