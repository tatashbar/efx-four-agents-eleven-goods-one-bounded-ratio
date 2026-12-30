# Computations of Part V

This folder holds the programs that belong to Part V of the paper (`paper/efx_part5_pair_demand_maximin_shares_complexity.tex`) and their saved outputs. Each program goes through all allocations of one given instance with exact integers. The programs use no network and no solver, and none writes a file. The Python programs need only the standard library of Python 3.

One theorem rests on such an enumeration: in Chapter 64, that the factor 38/39 for goods is best possible. The two instances of Chapter 62, the example with small integers in Chapter 57 and the example with chores in Chapter 64 are also covered. The main result of Part V, complete EFX for five pair-demand agents in Chapter 72, uses no program.

| Program | Chapter | What it checks | Expected output | Rerun for this version |
| --- | --- | --- | --- | --- |
| `check_instances.py` | 57, 62, 64 | The four instances of the JavaScript programs below, enumerated again in Python. It stops with an error if a count is different. | `check_instances.log` | yes |
| `three_agent_all_but_one_chores.py` | 64 | Three agents and the nine chores of Feige, Sapir and Tauber: all 19683 assignments. Each share is 43, and in every assignment some agent has a cost of at least 44. | `three_agent_all_but_one_chores.log` | yes, identical |
| `three_agent_all_but_one_goods.js` | 64 | Three agents and ten goods: all 59049 assignments. Two agents have their full share 39 K in 24674 of them, for K = 161, and the smallest value is then at most 38 K + 2. | see below | no |
| `common_partition_three_agents_nine_goods.js` | 62 | Three agents and nine goods in two categories: all 540 assignments with three goods for each agent. 178 are EF1, and each of these is dominated by a lottery. | see below | no |
| `common_partition_four_agents_eight_goods.js` | 62 | Four agents and eight goods in two categories: all 576 assignments with one good of each category for each agent. 96 are EF1, and each of these is dominated by a lottery. | see below | no |
| `three_agent_mms_efx_eleven_goods.js` | 57 | Three agents and eleven goods with integer values up to 96: all 177147 assignments. Each share is 153. One assignment gives all three shares, 353 are EFX, and none does both. | see below | no |

To repeat the runs of the two Python programs:

```
cd code/part5
sh verify_all.sh
```

Together they take less than half a minute. They were run with Python 3.11 on Windows; "identical" means equal to the output saved earlier.

The JavaScript programs need Node (`node three_agent_all_but_one_goods.js`, and so on). They were not run again for this version, because Node is not installed on the computer used for it. The counts in the table are those of their earlier runs, and `check_instances.py` gives the same counts. The programs for Chapters 62 and 64 are also printed in Notes 62.1, 62.2 and 64.1 of the supplement to Part V.

An enumeration of one instance says nothing about other instances. The general statements of these chapters are proved in the text, and where they use results of other authors this is said there.
