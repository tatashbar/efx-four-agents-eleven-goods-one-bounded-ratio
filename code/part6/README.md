# Computations of Part VI

This folder holds the programs that belong to Part VI of the paper (`paper/efx_part6_pair_demand_threshold_three_valued_goods_chores.tex`) and their saved outputs. They check examples and small cases with exact integers or fractions. They are not proofs, and no theorem of Part VI rests on them. The programs use no network and no solver, and none writes a file. The Python programs need only the standard library of Python 3.

| Program | Chapter | What it checks | Saved output | Run for this version |
| --- | --- | --- | --- | --- |
| `chores_partition_reduction.py` | 73 | Two examples of the construction with four agents, for the data 2,2 and 2,4 of the partition problem. The allocations are listed by the numbers of chores of each type: 3185000 and 5096000 cases. In the first example 6 cases are EFX, which stand for 199584 allocations of labeled chores; in the second example, which cannot be halved, none is. | `chores_partition_reduction.log` | no, it is slow |
| `chores_partition_reduction.js` | 73 | The same two examples, written in JavaScript for Node. | `chores_partition_reduction_js.log` | no |
| `small_profiles_enumeration.py` | 74, 76, 77 | Small profiles from a random generator with a fixed seed, all allocations of each listed. Chapter 74: 48 profiles with two personal values, each with an allocation that is EFX and Pareto optimal. Chapter 76: 96 profiles with three common values, each with an EFX allocation. Chapter 77: 48 profiles of chores with a low cost and a high band, each with an EFX allocation. It does not run the constructions of the chapters. | `small_profiles_enumeration.log` | yes |
| `hidden_choice_menus.py` | 75 | All partitions into piles for three examples. With three piles, six chores and one hidden choice no partition serves for all choices. For four piles the best factor is 5/4 with one hidden choice and 15/11 with two. | `hidden_choice_menus.log` | yes |
| `three_level_goods_scheduler.py` | 76 | The algorithm of the chapter for common values 1, M, H with 1 < M < H <= M+1. It reads one profile in JSON from the standard input, as in the example below. | none | yes, with the example below |
| `three_level_goods_check.py` | 76 | Runs `three_level_goods_scheduler.py` on 3168 profiles with rational values, one to eight agents and at most 34 goods, and checks that each result is EFX. | `three_level_goods_check.log` | yes |
| `chore_band_rounds.py` | 77 | The rounds of cheapest choices and the matching step on given examples. | `chore_band_rounds.log` | yes |
| `pair_demand_seven_eight_agents.py` | 78 | The examples with seven and eight agents. The bundles that keep the lower bounds are forced; all 49 and 64 ways to add the last two goods fail to be EFX. Two other allocations of each example are EFX. | `pair_demand_seven_eight_agents.log` | yes |
| `pair_demand_seven_or_more_parameters.py` | 78 | The second set of weights for 7 to 20 agents: the starting bundles, one EFX allocation and the inequalities of the proof. Each line gives the number of agents, the number of goods and the share 39/50 of the lower bound (3/4 + 3 epsilon with epsilon = 1/100). | `pair_demand_seven_or_more_parameters.log` | yes |

To run the quick Python programs, together about half a minute:

```
cd code/part6
sh verify_all.sh
```

`sh verify_all.sh --full` also runs `chores_partition_reduction.py`. On Windows run each program with `python` in place of `python3`. The program in JavaScript needs Node: `node chores_partition_reduction.js`.

An example for the algorithm of Chapter 76; each row of `values` belongs to one agent:

```
echo '{"M":"5/2","H":"3","values":[["1","5/2","3"],["3","1","5/2"]]}' | python3 three_level_goods_scheduler.py
```

It prints `{"bundles": [[2, 1], [0]], "efx": true}`; the goods are numbered from 0.

The programs marked "yes" were run for this version with Python 3.11, and every check passed with the same numbers as before. The outputs of the two programs for Chapter 73 are those of an earlier run.

An enumeration of one example says nothing about other examples. The proofs are in Part VI and in its supplement.
