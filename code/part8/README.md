# Computations of Part VIII

This folder holds the programs that belong to Part VIII of the paper (`paper/efx_part8_goods_chores_existence_frontiers_limits.tex`) and their saved outputs. They use exact integers or fractions. They use no network and no solver, and none writes a file. The Python programs need only the standard library of Python 3.

Three theorems of Part VIII rest on computation:

- Theorem VIII.132.1: that a PMMS allocation exists for at most seven goods rests, in the case in which the sets of the three best goods of the two pair-demand agents have exactly two goods in common, on an enumeration of 1728 rank orders. Three different programs give the same counts: `seven_goods_orders.js`, `seven_goods_orders_second.js` and `check_examples_ch128_132.py`. The last one was run for this version.
- Theorem VIII.132.2: that the example with eight goods has no PMMS allocation rests on a count over its 6561 allocations. `check_examples_ch128_132.py` makes this count and was run for this version; `eight_goods_short_rule.js` gave the same numbers in an earlier run.
- Theorem VIII.137.1: that some agent can gain at least 1/30 rests on a certificate with rational numbers. `partition_matroids_certificate.js` checks it, and so does `check_examples_ch136_142.py`, which uses only the two tables printed in the chapter and was run for this version.

All other programs check examples. They are not proofs, and no other theorem of Part VIII rests on them.

## Programs in Python

All were run for this version.

| Program | Chapter | What it checks | Saved output |
| --- | --- | --- | --- |
| `welfare_floor_reductions.py` | 100 | One yes and one no instance of the reductions. With four agents and eight goods, 65536 allocations each: 316 EFX allocations, 4 of them with the largest welfare, in the yes instance, and 288 and none in the no instance. Two smaller instances with three agents and five goods. | `welfare_floor_reductions.log` |
| `weighted_ray_chores.py` | 102 | Twelve examples, the two extreme allocations for 2 to 7 agents, and 260 comparisons of the short form of the least-load step with the step done chore by chore. | `weighted_ray_chores.log` |
| `goods_chores_two_rays.py` | 103 | Twelve examples and a grid of 450 small cases. | `goods_chores_two_rays.log` |
| `public_ratio_coalitions.py` | 104 | No coalition gains in any of 588544 joint changes of reports in three small cases. | `public_ratio_coalitions.log` |
| `near_identical_partition.py` | 105 | The reduction on 24 small instances, 48882 allocations. | `near_identical_partition.log` |
| `two_weights_selection.py` | 106 | Three agents and at most five goods: 11628 profiles and 743629 allocations chosen by the rule, all EFX. | `two_weights_selection.log` |
| `integer_ratio_recycling.py` | 106 | The exchange steps of the proof for five values of H, 58140 profiles. | `integer_ratio_recycling.log` |
| `common_scores_matching.py` | 108 | The matching and greedy steps on 3195 small additive examples. Another 3525 do not meet the condition of the theorem and are left out. | `common_scores_matching.log` |
| `separable_leading_scores.py` | 108 | The same on 13175 examples with values that need not be additive; 13405 others do not meet the condition. | `separable_leading_scores.log` |
| `one_unallocated_good.py` | 111 | The numbers of 75 examples for 5, 6, 7, 8 and 12 agents: the given partial allocation is EFX, the number of agents below their favorite good is right, and a complete EFX allocation is given. It does not go through all allocations. | `one_unallocated_good.log` |
| `check_examples_ch121_127.py` | 121, 122, 127 | Examples printed in the three chapters. It prints, for the examples of Chapter 122, the only partial EFX allocation that meets the lower bounds and that the printed complete allocations are EFX; for twelve pairs of demand numbers in Chapter 121, no completion without loss but another allocation with both properties; and for Chapter 127 the number 11 and the best factors 1/5, 2/3, 5/9 and 3/4 of four examples. | `check_examples_ch121_127.log` |
| `check_examples_ch128_132.py` | 128, 132 | It prints, for the example with six goods, 729 allocations and no PMMS one; for the example with eight goods, 672 allocations without an objection of the two pair-demand agents, no PMMS one and 220 EFX ones; and for seven goods the counts of all 1728 rank orders, each with at least 32 bundles that serve the third agent. | `check_examples_ch128_132.log` |
| `check_example_ch135.py` | 135 | The example in which a partial division cannot be completed. It prints the only assignment that meets all comparisons, with the good g unallocated, and that the printed complete allocations for four and for five agents are EFX. | `check_example_ch135.log` |
| `check_examples_ch136_142.py` | 136 to 139, 141 | The certificate of Chapter 137 (22 weights with the sum 30 and 23 profiles with the sum 1), and examples and numbers of Chapters 136, 138, 139 and 141. It prints one line with "ok" for each of the five chapters. | `check_examples_ch136_142.log` |
| `fixed_core_margins.py` | 146, 147 | Three examples in which the margins are reached, and one yes and one no instance of the reduction. | `fixed_core_margins.log` |
| `seeded_pareto_and_coalitions.py` | 148, 149 | All 16 allocations of the example with four goods, and all fair allocations of the examples with five and six goods. | `seeded_pareto_and_coalitions.log` |

To run them, together about two and a half minutes:

```
cd code/part8
sh verify_all.sh
```

On Windows run each program with `python` in place of `python3`. The options used for two of them are in `verify_all.sh`.

The programs were run with Python 3.11. Except for the running times and the version of Python the numbers are the same as in an earlier run. `one_unallocated_good.py` had not been run before. The four programs whose names begin with `check_example` were written for this version from the text of the chapters.

`welfare_floor_reductions.py` is the same program as `code/goods-reductions.py` of the separate text "The Computational Limits of EFX for Goods and Chores: No FPTAS Unless P = NP" (https://github.com/tatashbar/computational-limits-of-efx-goods-and-chores). Only comments, labels and the names of functions differ.

## Programs in JavaScript

These need Node and were not run again for this version. Where a saved output is named, it is that of an earlier run.

| Program | Chapter | What it checks | Saved output |
| --- | --- | --- | --- |
| `favorite_floor_four_agents.js` | 116 | Four agents and seven goods. In none of the 20 allocations that are EFX and PMMS do more than two agents reach the value of their favorite good. | `favorite_floor_four_agents.log` |
| `favorite_floor_all_sizes.js` | 116 | The example for three, four and five agents. | `favorite_floor_all_sizes.log` |
| `favorite_floor_robust.js` | 116 | The version with a part of the favorite good, for three, four and five agents. | `favorite_floor_robust.log` |
| `demand_cap_fixed_floors.js` | 119 | The best PMMS factor among the EFX allocations that give everybody the value of her favorite good, in six examples. | `demand_cap_fixed_floors.log` |
| `demand_cap_factors.js` | 119 | The examples that reach the factors, for 1 to 8 goods that count: 120 checks. | `demand_cap_factors.log` |
| `eleven_good_offer.js` | 122 | The part with eight goods of the example with eleven goods: 20 partial allocations meet the lower bounds, one is EFX, and it is not complete. | `eleven_good_offer.log` |
| `seven_goods_orders.js` | 132 | The 1728 rank orders with seven goods. In each at least 32 bundles serve the third agent. | `seven_goods_orders.log` |
| `seven_goods_orders_second.js` | 132 | The same by a second program, with the same counts. | `seven_goods_orders_second.log` |
| `eight_goods_short_rule.js` | 132 | The example with eight goods: of 6561 allocations none is PMMS and 220 are EFX. | `eight_goods_short_rule.log` |
| `eight_goods_table.js`, `eight_goods_table_second.js`, `eight_goods_table_third.js` | 132 | The example with eight goods, with the values of the third agent found step by step, by three programs. | none kept |
| `partition_matroids_certificate.js` | 137 | The exact check of the certificate in `partition_matroids_certificate.json`. It ends with PASS. | `partition_matroids_certificate.log` |
| `public_order_five_types.js` | 145 | A test of one restricted case: three agents, six goods and five types. It finds a truthful rule there. It says nothing about the general question. | `public_order_five_types.log` |

`sh verify_all.sh --js` also runs these programs, except the last one, which has a time limit of its own.

An enumeration of one example says nothing about other examples. The proofs are in Part VIII and in its supplements.
