# Computations of Part IX

This folder holds the programs that belong to Part IX of the paper (`paper/efx_part9_capped_demand_existence_efficiency_seed_preservation.tex`) and their saved outputs. They check examples with exact integers or fractions, except for one example in `check_examples_ch156.py` with decimal numbers. They are not proofs, and no theorem of Part IX rests on them. The programs use no network and no solver, and none writes a file. They need only the standard library of Python 3.

All were run for this version.

| Program | Chapter | What it checks | Saved output |
| --- | --- | --- | --- |
| `capped_demand_examples.py` | 150 to 155 | Examples with three and four agents who value a bundle at its two best goods. The allocations of the proofs are built, and their EFX, PMMS and GMMS factors and Pareto optimality are checked. The examples that reach the limits of Chapters 152 and 153 are enumerated. | `capped_demand_examples.log` |
| `seed_block_widths.py` | 156 | Seven examples with all their allocations. In five, two allocations keep the given utilities, and none is both EFX and Pareto optimal. In the other two, no allocation that keeps them is EFX. Every example has a complete EFX allocation. | `seed_block_widths.log` |
| `five_agents_and_blocks_examples.py` | 156, 157 | Three examples that show where a method for five additive agents stops, and six examples on the utilities of a given division. None is an example without an EFX allocation. | `five_agents_and_blocks_examples.log` |
| `check_examples_ch156.py` | 156 | All complete allocations of the examples printed in Chapter 156. For each example it prints the allocations in which nobody loses; in the examples with Pareto optimality these are two, one of them EFX, and none both EFX and Pareto optimal. The last line is a small example with three goods that is not printed in the chapter. | `check_examples_ch156.log` |

To run them, together less than half a minute:

```
cd code/part9
sh verify_all.sh
```

On Windows run each program with `python` in place of `python3`.

The programs were run with Python 3.11, and the numbers are the same as in an earlier run. `check_examples_ch156.py` was written for this version from the text of the chapter. In the last two columns of `seed_block_widths.log` and in the other outputs a bundle is given by a number whose binary digits name its goods.

One further test with a solver, for a question of Chapter 157, is not part of this folder. It needs a solver library, it was not run again, and no statement uses it.

An enumeration of one example says nothing about other examples. The proofs are in Part IX and in its supplement.
