# Exact computations

Three programs in Python 3, with their input data and saved outputs. They use exact integers or exact linear arithmetic, no random numbers and no network. They corroborate two sub-branches of the proof in Appendix A of the paper and recompute the counts of Section 5. They are not premises of the proofs: no statement of the paper rests on them.

| Program | What it checks | Input data | Saved output |
| --- | --- | --- | --- |
| `verify_examples.py` | Enumerates all complete allocations of the seven-good example of Chaudhury, Garg and Mehlhorn (their Theorem 21): 21 are EFX, and 2, 13 and 4 of them preserve the utilities of the pairs 1,2, then 1,3, then 2,3; none preserves all three. Repeats this for a strictly positive perturbation. Recounts one numerical example for each of the two solver programs. Checks the four rows given in Section 5 and finds a complete EFX allocation for them. | the two `*_positive_control.json` files and the two certificates | `examples_replay.log` |
| `replay_source2_quad.py` | A sub-branch of the case "Source 2 a quadruple" of Appendix A: nine goods, shape 2,4,2, both the retained and the discarded part of source 2 are pairs, protected pair 2,3. It assumes further inequalities that the branch in the paper does not assume (for example, agent 3 values each of the two retained goods of source 2 below c, and agent 1 values c+b' above a+d+e), so it covers a part of that branch only. It takes a fixed list of 293 reallocations and shows with the Z3 solver that the inequalities of the configuration can hold (`sat`), but not together with the failure of every reallocation on the list (`unsat`). | `source2_quad_certificate.json` | `source2_quad_replay.log` |
| `replay_sink_323.py` | The branch "Shape 3,2,3, sink minimum cardinality two" of Appendix A in which the retained part of source 1 is a pair, the protected pair is 2,3, agent 1 is a champion of the sink with two goods, agent 2 is not, and agent 1 rejects the cut a_0+e. It takes a fixed list of 627 reallocations and shows in the same way that at least one of them always works. It does not follow the argument printed in the paper for this branch. | `sink_323_certificate.json` | `sink_323_replay.log` |

The conditions of the two branches are written into the programs with short comments; they are not derived there. The certificates are lists of bundles written as bit masks. The programs check that the listed bundles are nonempty and disjoint before they call the solver. The answers of the solver are not themselves checked by a second program.

## Requirements

- Python 3.10 or later.
- `verify_examples.py` needs only the standard library.
- The two `replay_*.py` programs need the Z3 shared library. On Linux it is `libz3.so.4`, for example from the package `libz3-4`.

## How to run (Linux)

From this folder:

```
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
```

On a desktop computer the first two took a few seconds each and the third two to three minutes.

## Windows

The two `replay_*.py` programs load the solver in one line, `z=c.CDLL('libz3.so.4')`. On Windows this library name does not exist. Install the solver with `pip install z3-solver` and replace the name in that line by the full path of `libz3.dll`, which lies in the folder `z3/lib` of the installed package. Nothing else has to be changed. `verify_examples.py` runs as it is.
