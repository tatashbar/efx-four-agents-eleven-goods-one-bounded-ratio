# Computations of Part IV

This folder holds the programs that belong to Part IV of the paper (`paper/efx_part4_pareto_efficiency_capped_demand_complexity.tex`) and their saved outputs. No proof of Part IV rests on them: they give examples and test small cases. The Python programs use exact integers and fractions and need only the standard library of Python 3. No program uses the network or a solver, and none writes a file.

The outputs and the names in the programs refer to the chapters by a letter and a number: O21 is Chapter 21, O46 is Chapter 46, and so on.

| Program | Chapter | What it checks | Expected output | Rerun for this version |
| --- | --- | --- | --- | --- |
| `finite_controls.py` | 21, 22, 29, 33, 43, 44 | 21 and 22: one example with identical capped demand, where the best total value of an EFX allocation is 12 against 14 and no allocation is EFX and Pareto optimal. 29: the given partial allocation of the example and one complete EFX allocation; that the partial one cannot be completed without loss is proved in the text. 33: fifteen small instances with two types of goods, all allocations and all trades between two agents. 43: the arithmetic of the formula. 44: one instance, the truthful report and two false reports. | `finite_controls.log` | yes, identical |
| `o46_k_demand_exact.py` | 46 | The algorithm that counts EFX allocations, on ten instances with a known count and forty random small ones with fixed seeds, compared with full enumeration. The version for few types of weights and the listing of allocations are not implemented. | `o46_k_demand_exact.log` | yes, identical |
| `replicate_O47_first_surplus.py` | 47 | The examples with n = 4, 5, 6 agents and n+1 goods: all 240, 1800 and 15120 allocations with one pair and no empty bundle; none is EF1 for both valuations. That every other allocation fails is proved in the text. | `replicate_O47_first_surplus.log` | yes, identical |
| `o50_bivalued_cap.py` | 50 | The construction of the chapter on 360 instances with ratios at most two, 100 with any ratios and many goods, and 180 with any number of goods and values that may be zero; each output is checked for EFX and for at most one large bundle. | `o50_bivalued_cap.log` | yes, identical |
| `efx_c2_strict_monotone_bounded_search_20261229.js` | 17 | A search for a counterexample with three agents and five goods, on 20000 random integer valuations. | see below | no |

To repeat the runs of the four Python programs:

```
cd code/part4
sh verify_all.sh
```

Each run takes less than ten seconds. The programs were run with Python 3.11 on Windows; "identical" means equal to the saved output apart from the line ends. `replicate_O47_first_surplus.py` also has the options `--alpha` and `--beta` for approximate factors; no run with them is recorded here.

The JavaScript program was not run again: Node is not installed on the computer used for this version, and the program writes its result with a function `text()` of the environment in which it was run. The recorded result with the seed 0x91e10da5: all 20000 instances were treated, 73319 EFX allocations and 9402217 comparisons were tested, and every instance had an EFX and Pareto optimal allocation. This is a check of these instances only. The general statement is proved in Chapter 17.
