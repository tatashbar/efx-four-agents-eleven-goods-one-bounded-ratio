# Computations of Part VII

This folder holds the programs that belong to Part VII of the paper (`paper/efx_part7_chore_hardness_truthful_mechanisms_secretive_agents.tex`) and their saved outputs. They check examples with exact integers or fractions. They are not proofs, and no theorem of Part VII rests on them. The programs use no network and no solver, and none writes a file. The Python programs need only the standard library of Python 3.

| Program | Chapter | What it checks | Saved output | Run for this version |
| --- | --- | --- | --- | --- |
| `hidden_choice_two_types.js` | 80 | Three piles and six chores of two types. None of the 729 labeled partitions is fair for every hidden choice. | `hidden_choice_two_types.log` | no |
| `seed_completion_pareto_example.py` | 81 | Two agents and five goods. Six of the 32 allocations keep the values of the seed and one of them is EFX; another allocation is a Pareto improvement of it. | `seed_completion_pareto_example.log` | yes |
| `seed_three_pairs.js` | 85 | Three agents, eight goods and a seed of three pairs. Of the 6561 allocations 22 keep the seed utilities, 62 are EFX, and none does both. | `seed_three_pairs.log` | no |
| `seed_three_pairs_details.js` | 85 | The same example by a second program, with the values of one EFX allocation. | `seed_three_pairs_details.log` | no |
| `floors_three_and_four_agents.js` | 85 | The example above and two examples with four agents and nine goods: of 262144 allocations 35 meet the lower bounds, 526 are EFX, and none does both. | `floors_three_and_four_agents.log` | no |
| `designated_agent_examples.js` | 86 | An example of the platform AFTD with four agents and nine goods, and its extension to five agents and eleven goods. No complete EFX allocation gives the designated agent her best partial EFX utility. | `designated_agent_examples.log` | no |
| `transversal_completion.py` | 88 | The procedure of the chapter with exact fractions, on the cyclic examples for 4 to 8 agents and on an example in which the condition of the theorem fails. Each EFX allocation is checked. | `transversal_completion.log` | yes |
| `hidden_choice_reduction_examples.py` | 93 | Six small instances of the reduction. The best factor is 1 in the three cases in which the numbers can be divided, and 66/65, 118/117 and 222/221 in the other three. | `hidden_choice_reduction_examples.log` | yes |

To run the three Python programs, together about half a minute:

```
cd code/part7
sh verify_all.sh
```

`sh verify_all.sh --js` also runs the programs in JavaScript, which need Node. On Windows run each Python program with `python` in place of `python3`.

The programs marked "yes" were run for this version with Python 3.11, and the numbers are the same as before. The outputs of the programs in JavaScript are those of an earlier run.

The programs for the reduction with a fixed number of agents (Part VI, Chapter 73) are in `code/part6`. There is no program for Chapter 79 here. A separate text, "The Computational Limits of EFX for Goods and Chores: No FPTAS Unless P = NP" (https://github.com/tatashbar/computational-limits-of-efx-goods-and-chores), gives its theorem with its corollary, and further complexity results for goods and for identical valuations.

An enumeration of one example says nothing about other examples. The proofs are in Part VII and in its supplement.
