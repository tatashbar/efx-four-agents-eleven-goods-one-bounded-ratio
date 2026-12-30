# Computations of Part III

This folder holds the programs that belong to Part III of the paper (`paper/efx_part3_pair_demand_frontiers_complexity.tex`) and their saved outputs. All arithmetic is exact (integers and fractions). No program uses the network, a solver or floating-point numbers for a result, and none writes a file. The ten Python programs need only the standard library of Python 3.

Theorems of Chapter 7 on four or more agents and on two protected agents rest on one enumeration in `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py` (line G of its output): the 19683 allocations of nine goods to three agents. All other checks are examples or tests of small cases. The general statements are proved in the text and do not use them.

Some outputs name the chapters by letters: A to O are Chapters 1 to 15.

| Program | Chapter | What it checks | Expected output | Rerun for this version |
| --- | --- | --- | --- | --- |
| `remaining_A_B_D_H_I_J_L_controls.py` | 1, 2, 4, 8, 9, 10, 12 | A: none of the 729 divisions of the six-good example is robust. B: for five goods, the correspondence between fair allocations and local maxima, and submodularity. D: examples without an EFX and fractionally Pareto optimal allocation. H: 4096 profiles of true values, false reports and values of the other agent, all values 1 or 2, four goods: no gain above 4/3. I: an order on the 32 subsets of five goods that is cancelable and not given by an additive valuation. J: the coverage valuations with one hidden set, six goods. L: the least number of copies in the example with two agents and two types. | `remaining_A_B_D_H_I_J_L_controls.log` | yes, identical |
| `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py` | 3, 6, 7, 11, 13, 15 | C: small yes and no cases of the reductions. F: all 81 allocations for three members of the family; exactly four are EFX, and the certificate against a lottery holds. G: the seven-good instance for the lower bound; the enumeration of the nine-good instance; the four-agent instance for the constant 100. K: the instances for the factor 1/2 at three values. M: the examples for the factors 1/2, 0 and k/(2k-1), and one with zero values. O: three instances with two values for each agent, by enumeration of all states. | `efx_RETAINED_C_F_G_K_M_O_REPLICATION.log` | yes, identical |
| `efx_ordinal_exact_prefix_factor_checker.py` | 5 | Computes the EFX factor that a given allocation has for every valuation with given rankings, in two ways, and compares them on small cases. It does not decide whether an allocation exists. | `efx_ordinal_exact_prefix_factor_checker.log` | yes, identical |
| `pair_demand_nine_goods.py` | 11 | The example with four pair-demand agents and nine goods: enumerates all 262144 complete allocations. 76 are EFX, and none of them keeps the four values of the given partial allocation. | `pair_demand_nine_goods.log` | written for this version, run twice, identical |
| `efx_ordinal_N_two_arbitrary_tier_exact_fixture_checker.py` | 14 | Five instances with a given allocation each: the condition on the weights and EFX. It does not run the construction of the proof. | `efx_ordinal_N_two_arbitrary_tier_exact_fixture_checker.log` | yes, identical |
| `O_unrestricted_same_interval_controls.py` | 15, existence | Five instances: enumerates all allocations and markings, takes a maximal state of the proof and checks that it is EFX and Pareto optimal. It imports `efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`. | `O_unrestricted_same_interval_controls.log` | yes, identical |
| `efx_O_UNRESTRICTED_EXACT_FINITE_CHECKER.py` | 15, existence | Five further instances, with every maximal state checked. | `efx_O_UNRESTRICTED_EXACT_FINITE_CHECKER.log` | yes, identical |
| `efx_O_HARMONIC_EXACT_ALGORITHM_SOURCE.py` | 15, algorithm | The polynomial-time algorithm (`solve`), run on eleven instances; each output is checked for EFX, and for Pareto optimality by enumeration of all allocations. | `efx_O_HARMONIC_EXACT_ALGORITHM_SOURCE.log` | yes, identical |
| `O_harmonic_bounded_deterministic_controls.py` | 15, algorithm | The same algorithm on 120 small instances made with the fixed seed 20261229, with the same checks. It imports the program of the row above. | `O_harmonic_bounded_deterministic_controls.log` | yes, identical |
| `efx_personalized_harmonic_sweep.py` | 15, algorithm | The same algorithm written in another way, on eleven instances, with the same checks. | `efx_personalized_harmonic_sweep.log` | yes, identical |

To repeat a run and compare:

```
cd code/part3
python3 remaining_A_B_D_H_I_J_L_controls.py
```

Each run takes less than a minute. The programs were run with Python 3.11 on Windows; "identical" means equal to the saved output apart from the line ends.

## The folder `chapter15_second_implementation/`

A second implementation written from the text of the proof, in C++ with exact integers. It has four files.

- `sweep.h`: the algorithm. It stops with an error if an inequality of the proof fails on the way.
- `verify_core.h`: checks that an allocation is complete and EFX, and Pareto optimal by enumeration of all allocations.
- `grid.cpp`: all instances with n agents and m goods up to renaming, with nine ratios of the high to the low value. Output for n = 2 with m <= 7, n = 3 with m <= 7 and n = 4 with m <= 6: `grid.log`.
- `stress.cpp`: random instances with up to 20 agents and 150 goods. EFX is checked directly; Pareto optimality by enumeration where there are at most two million allocations, and otherwise by the condition of the proof. Output for four seeds: `stress.log`.

In all of these instances, about 38 million, the algorithm ended with an allocation that passed the checks. To repeat a part of it with the GNU compiler:

```
cd chapter15_second_implementation
g++ -O3 -march=native -fopenmp -o grid grid.cpp
g++ -O3 -march=native -o stress stress.cpp
./grid 3 5
./stress 200000 4 9 1
```

Rerun for this version: all lines of `grid.log` except n = 4 with m = 5 and m = 6, and the first two lines of `stress.log`; identical. The remaining lines are recorded from the original run.
