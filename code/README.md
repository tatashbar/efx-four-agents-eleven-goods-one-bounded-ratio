# Exact computations

Programs in Python 3, with their input data and saved outputs. The answers rest on exact integers, exact fractions or exact linear arithmetic, and no program uses the network. The programs in this folder corroborate two sub-branches of the proof in Appendix A of the paper, recompute the counts of Section 8 and give examples for Theorems 1, 3, 4 and 24. They are not premises of the proofs. The folder `ratio3_chamber/` is different: Theorem 14 of the paper rests on it. "The paper" is Part I in this file. The files for Part II are in the folder `part2/`, those for Part III in the folder `part3/`, those for Part IV in the folder `part4/`, those for Part V in the folder `part5/`, those for Part VI in the folder `part6/`, those for Part VII in the folder `part7/`, those for Part VIII in the folder `part8/` and those for Part IX in the folder `part9/`; each has its own README.

## The programs in this folder

| Program | What it checks | Input data | Saved output |
| --- | --- | --- | --- |
| `verify_examples.py` | Enumerates all complete allocations of the seven-good example of Chaudhury, Garg and Mehlhorn (their Theorem 21): 21 are EFX, and 2, 13 and 4 of them preserve the utilities of the pairs 1,2, then 1,3, then 2,3; none preserves all three. Repeats this for a strictly positive perturbation. Recounts one numerical example for each of the two solver programs. Checks the four rows given in Section 8 and finds a complete EFX allocation for them. | the two `*_positive_control.json` files and the two certificates | `examples_replay.log` |
| `replay_source2_quad.py` | A sub-branch of the case "Source 2 a quadruple" of Appendix A: nine goods, shape 2,4,2, both the retained and the discarded part of source 2 are pairs, protected pair 2,3. It assumes further inequalities that the branch in the paper does not assume (for example, agent 3 values each of the two retained goods of source 2 below c, and agent 1 values c+b' above a+d+e), so it covers a part of that branch only. It takes a fixed list of 293 reallocations and shows with the Z3 solver that the inequalities of the configuration can hold (`sat`), but not together with the failure of every reallocation on the list (`unsat`). | `source2_quad_certificate.json` | `source2_quad_replay.log` |
| `replay_sink_323.py` | The branch "Shape 3,2,3, sink minimum cardinality two" of Appendix A in which the retained part of source 1 is a pair, the protected pair is 2,3, agent 1 is a champion of the sink with two goods, agent 2 is not, and agent 1 rejects the cut a_0+e. It takes a fixed list of 627 reallocations and shows in the same way that at least one of them always works. It does not follow the argument printed in the paper for this branch. | `sink_323_certificate.json` | `sink_323_replay.log` |
| `verify_wider_scope.py` | Two examples with four agents and eleven goods in which two agents satisfy the condition of Theorem 3 with a ratio above three, in the second example with one good of value zero. For each it finds a complete EFX allocation and prints it as four bit masks. It illustrates the theorem and proves nothing in general. | none | `wider_scope.log` |
| `verify_revision3.py` | Three examples with four agents and eleven goods, each with a complete EFX allocation that it finds: one agent satisfies the condition of Theorem 1 with a ratio above two; three agents satisfy the condition of Theorem 4 but not those of Theorems 1 and 3; and three agents satisfy it with two goods of value zero. Two examples with three agents and eleven goods for Theorem 24, one that starts from a partial allocation and has two agents with three disjoint high pairs, and one in which all three agents have them; for each it finds a complete EFX allocation above the thresholds. It uses exact integers, illustrates the theorems and proves nothing in general. | none | `revision3_examples.log` |

The conditions of the two branches are written into the programs with short comments; they are not derived there. The certificates are lists of bundles written as bit masks. The programs check that the listed bundles are nonempty and disjoint before they call the solver. The answers of the solver for these two programs are not themselves checked by a second program.

## The folder `ratio3_chamber/`

This is the computation of Appendix E of the paper, on which Theorem 14 rests: favorite offer of three goods, envied bundle of two goods, one agent of ratio at most three.

| File | What it is |
| --- | --- |
| `generate_cegar.py` | The program that made the formula. It writes down necessary conditions on a counterexample in the chamber as linear conditions over the reals, asks the Z3 solver for a solution, and adds new necessary conditions each time the solver returns one. It has a time limit of about one minute, so a run on another computer may stop earlier or learn other conditions. It need not be run again to check the result. |
| `run.log` | The saved output of that run: 521 conditions at the start, two rounds with 241 and 259 new conditions, and no solution in round 3. |
| `final.smt2` | The final formula in the SMT-LIB format: 1021 conditions, 817237 bytes. |
| `verify_learned.py` | Builds the 521 starting conditions again and checks, in exact arithmetic and without a solver, that each of the 500 added conditions comes from an allocation of one of the four permitted kinds. Then it compares the result with `final.smt2` byte for byte. It builds the starting conditions with the same lines of code as `generate_cegar.py`, so it does not test these conditions separately; they are derived in Appendix E. |
| `replay_final_z3py.py` | Checks the size and the SHA-256 sum of `final.smt2` and gives the formula to the Z3 solver of the Python package `z3-solver`, on any system. Several minutes; only the answer `unsat` is accepted. |
| `replay_final.py` | Does the same with the system library `libz3.so.4` on Linux and a limit of 300 seconds. On a slower or busy computer this limit can be too short: other runs of the same formula took 165 to 294 seconds. |
| `independent_replay.log` | The saved output of a run of `replay_final.py` (74 seconds). |
| `packaging_check.log` | The saved last lines of a run of `verify_learned.py`. |
| `result.json` | The main numbers of `run.log`, with the two solutions found on the way. |

In `generate_cegar.py` and `verify_learned.py` one comment line at the head was removed after these runs and no code was changed; `result.json` holds the hash of the present `generate_cegar.py` and names `verify_learned.py` as the checking program.

All these runs use the same solver, Z3. The next folder makes the answer independent of it.

### The folder `ratio3_chamber/certificate/`

The formula has two shapes, A and B, given by the value of its one Boolean variable. For each shape there is a certificate that `final.smt2` has no solution.

| File | What it is |
| --- | --- |
| `cert_A.json`, `cert_B.json` | The certificates: 136 and 120 lemmas. Each lemma is a short list of linear inequalities with positive rational multipliers whose combination is a contradiction, so these inequalities cannot all hold. |
| `check_cert.py` | Checks every lemma in exact fractions. Then it gives the Boolean form of the whole of `final.smt2`, with the shape fixed and with the lemmas added, to three propositional solvers (CaDiCaL, Glucose, MiniSat). It uses no Z3 and no floating point. |
| `enc.py` | Reads the formula and writes its Boolean form; used by `check_cert.py`. |
| `check_cert.log` | The saved output of the two runs. |
| `core_A.smt2`, `core_B.smt2` | The 47 and 40 conditions of `final.smt2` that the certificates use, each with the choice of the shape. They are small enough for other solvers: cvc5 1.5.0 and Z3 5.4.1 both answer `unsat` in a few seconds. The files have no `check-sat` line; add one to run a solver on them. |

The program `guided.py`, which the comments of these two programs name, searched for the lemmas. It is not supplied, because the check does not need it.

### What is trusted in each check

- `verify_learned.py`: that Python is correct. It says nothing about solutions of the formula, and it does not check the derivation of the starting conditions, which is in Appendix E.
- `replay_final.py` and `replay_final_z3py.py`: the Z3 solver.
- `check_cert.py`: the reader of the formula in `enc.py`, exact fractions in Python, and the propositional solvers, which agree with one another. Z3 is not used.
- No check was made in a proof assistant.

## Requirements

- Python 3.10 or later.
- `verify_examples.py`, `verify_wider_scope.py` and `ratio3_chamber/verify_learned.py` need only the standard library and run on any system.
- `replay_source2_quad.py`, `replay_sink_323.py`, `ratio3_chamber/replay_final.py` and `ratio3_chamber/generate_cegar.py` need the Z3 shared library. On Linux it is `libz3.so.4`, for example from the package `libz3-4`.
- `ratio3_chamber/replay_final_z3py.py` needs the Python package `z3-solver`, and `ratio3_chamber/certificate/check_cert.py` the Python package `python-sat`. Both exist for Windows, macOS and Linux.

## How to run (Linux)

From this folder:

```
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
python3 verify_wider_scope.py
cd ratio3_chamber
python3 verify_learned.py
python3 replay_final.py
```

On a desktop computer the first two took a few seconds each and the third two to three minutes. `verify_wider_scope.py` and `verify_learned.py` took about a second or two each, `replay_final.py` one to three minutes. `replay_final.py` stops after five minutes, and the answer `unknown` is then not a result.

## Theorem 14: commands for any system, including Windows

From this folder. On Linux and macOS write `python3` instead of `python`.

```
cd ratio3_chamber
python -m pip install z3-solver
python verify_learned.py
python replay_final_z3py.py
```

The last line of `verify_learned.py` must be `Frozen formula byte equality: PASS`. `replay_final_z3py.py` prints one line, which must contain `answer unsat`; it takes several minutes.

The certificate:

```
cd certificate
python -m pip install python-sat
python check_cert.py ../final.smt2 A cert_A.json
python check_cert.py ../final.smt2 B cert_B.json
```

Each of the last two commands takes a few seconds, and its last line must be `minisat22 without lemmas SAT | with lemmas UNSAT`; the two lines before it say the same for `cadical153` and `glucose4`. The output should agree with `check_cert.log`.

The programs check the SHA-256 sum of `final.smt2`, or print it. It is `eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016`. If a program that copies the files changes the line endings, the sum changes and the check fails; the file `.gitattributes` prevents this for git.

## Windows

The programs `replay_source2_quad.py`, `replay_sink_323.py` and `ratio3_chamber/replay_final.py` load the solver in one line that names `libz3.so.4`, for example `z=c.CDLL('libz3.so.4')`. On Windows this library name does not exist. Install the solver with `pip install z3-solver` and replace the name in that line by the full path of `libz3.dll`, which lies in the folder `z3/lib` of the installed package. Nothing else has to be changed. `verify_examples.py`, `verify_wider_scope.py` and `ratio3_chamber/verify_learned.py` run as they are.
