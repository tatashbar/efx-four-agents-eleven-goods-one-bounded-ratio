# Envy-Freeness up to Any Good with Pareto Efficiency: Sharp Thresholds, Capped Demand, and Complexity

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.6, 30 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25699327 (all versions); https://doi.org/10.5281/zenodo.25806419 (Version 1.6); https://doi.org/10.5281/zenodo.25793561 (Version 1.5); https://doi.org/10.5281/zenodo.25773413 (Version 1.4); https://doi.org/10.5281/zenodo.25737609 (Version 1.3); https://doi.org/10.5281/zenodo.25705494 (Version 1.2); https://doi.org/10.5281/zenodo.25701748 (Version 1.1); https://doi.org/10.5281/zenodo.25699328 (Version 1.0)

This record has five parts and four supplements. Part I is "Complete EFX for Four Additive Agents and Eleven Goods under Partial Restrictions on Valuations". Part II is "Complete Envy-Freeness up to Any Good: Structural Existence, Seeded Completion, and Computational Boundaries". Part III is "Envy-Freeness up to Any Good: Existence for Four Pair-Demand Agents, Sharp Fairness and Incentive Frontiers, and Complexity". Part IV has the title of the record. Part V is "Envy-Freeness up to Any Good for Five Pair-Demand Agents, Maximin Shares, and Complexity". Version 1.5 added Part IV and its supplement. Version 1.6 replaces supporting arguments in Chapter 42 of Part IV; no statement changed. Version 1.6 also adds Part V and its supplement.

**Part I.** A complete allocation is envy-free up to any good (EFX) if no agent envies another agent's bundle once any single good, including one she values at zero, is removed. For an agent, let s_1 <= s_2 <= ... be her values of single goods and s_max the largest. For four additive agents and at most eleven indivisible goods, a complete EFX allocation exists if (i) one agent has s_max <= s_1 + s_2, or (ii) two agents have s_max <= 2 s_1 + s_2, or (iii) three agents have s_max <= s_1 + s_2 + s_3; the other agents are unrestricted. Condition (i) holds when the agent's values are within a factor of two. For eleven goods, Kumar and Roy (2025) give existence when two or three agents satisfy a condition that for additive agents implies the one in (i), with arbitrary monotone valuations for the others. Also, a partial EFX allocation of at most nine goods among three agents with nonempty bundles can be completed so that two agents chosen in advance keep their utilities; all three can keep prescribed levels when enough disjoint pairs of goods are worth more. Further results are necessary conditions on counterexamples with eleven goods, not existence results; one is computer-assisted, and another has its case proofs in a supplement. These existence theorems use structural results of Li (2026), an unrefereed preprint.

**Part II.** For four additive agents and at most eleven goods, a complete EFX allocation exists if the largest value of a single good to one agent is at most the sum of her three smallest values; the other three agents are unrestricted. This proof is computer-assisted: it rests on recorded solver answers. It contains the existence theorems of Part I, whose proofs use no solver. For any number of goods, existence is given when one or two agents have few low values, a few equal dominant goods, or comparisons that agree with those of another agent. A second group of results starts from a given partial EFX allocation and asks when it can be completed without loss of utility: sharp bounds on the number of goods, exact limits for retained utility, priorities, quotas and comparisons along a graph, and completion at the factor 1/sqrt(2) for three additive agents. The bound of nine goods for three agents with different favorite goods and a result on three binary valuations and one unknown valuation are computer-assisted. A third group concerns computation: it is strongly NP-complete to decide whether a partial allocation can be completed with its bundles left in place, and whether an EFX allocation with bundles of equal size exists. Adding small goods to a given EFX allocation is earlier work: one good by Plaut and Roughgarden, two by the AFTD Project, three by Dugongue (14 December 2026), four by Li (29 December 2026). Proposition II.9.3 concerns two small goods and a partition that is fixed before the last valuation is known.

**Part III.** Four pair-demand agents always have a complete EFX allocation, for any finite number of goods. A pair-demand agent values a bundle by the sum of the two goods in it that she likes best; the weights of single goods are arbitrary nonnegative numbers that may differ between agents. Any partial EFX allocation of at most three such agents can be completed with no loss of value to anyone. For four agents it can be completed so that everyone keeps at least half of her value, and for four or more agents no larger share can be kept in general. For any number of pair-demand agents a complete EFX allocation exists when all but at most two of them satisfy a condition on their weights.

*Fairness and efficiency.* For positive additive values whose largest and smallest single value differ by a factor of at most R, an EFX and fractionally Pareto optimal allocation always exists exactly when there are at most as many goods as agents, or there are q goods for each agent with q at least 2 and R is at most q/(q-1), or R = 1. For a fixed number n of agents, the number of copies of the goods that makes such an allocation possible grows in the worst case like the power n-1 of the spread. When a complete EFX allocation of positive values is improved to a Pareto optimal one, the EFX factor that can be kept is 1/2 for two agents and four or more goods, and no positive constant for three or more agents with more goods than agents. Even with three agents and four goods of nearly equal values, there may be no lottery over complete EFX allocations that is envy-free in expectation.

*Incentives and information.* For two agents with additive values and at least four goods, a randomized rule that always returns a complete EFX allocation can secure to a truthful agent 3/4 of what any false report would give her, and no rule can secure more. A deterministic rule without any gain from false reports reaches the EFX factor 1/(m-2) for m goods and no larger one. Exact numbers of goods are given up to which one division into bundles stays EFX for the known agents whichever bundles are taken by agents whose values are unknown.

*Completion and mixed classes.* For three additive agents, completing a partial EFX allocation costs each agent at most her value of one unassigned good; this is conditional on two statements in an unrefereed preprint of Bu, He, Jin and Tao (2026). For four or more agents no such bound exists. Three additive agents and one agent with any monotone valuation have a complete allocation in which every EFX comparison holds, except at most one, which holds with factor (1+sqrt(13))/6, about 0.767. Complete EFX allocations exist when the fourth agent belongs to certain classes; for two of these classes, valuations with a strictly cancelable refinement and matroid rank functions, the result is conditional on lemmas of the same preprint.

*Complexity.* Finding an allocation in which one agent is envy-free and another is EFX can need exponentially many queries. It is coNP-complete to decide whether a given envy-free allocation is Pareto optimal even if two agents disagree on two goods only. Whether some allocation is EFX for every valuation with given rankings can be decided in polynomial time for two agents and is NP-complete for every fixed number of agents from three on. Finding an allocation that is both EFX and Pareto optimal can need exponentially many queries even where each property alone is easy.

*Two values for each agent.* When every agent has at most two positive values for single goods, which may depend on the agent, an EFX and Pareto optimal allocation exists and can be found in polynomial time. This is an independent proof of a result that Davidiuk and Ignatiev made public earlier on 29 December 2026 (https://github.com/VladimirDav/efx-po-personalized); their paper also gives a polynomial-time algorithm.

**Part IV.** For strictly monotone valuations and at most two goods more than agents, a complete allocation that is both EFX and Pareto optimal always exists; with three or more surplus goods this fails for some strictly monotone valuations. For positive additive agents it holds for four agents and seven goods, and for three surplus goods when all agents but one can be matched to different favorite goods. It also holds when all agents agree with one ranking of the bundles up to ties.

*Approximate forms.* When exact EFX and efficiency are not available together, factors are given: for goods of at most t types a factor that depends on t only, for two types the golden-ratio factor with fractional Pareto optimality, which is sharp, and for n additive agents the factor 1/n.

*Capped demand.* For agents who value a bundle at the sum of its k best goods with identical weights, every EFX allocation keeps a share of the largest total value that is computed exactly, and for two or more agents and k at least 2, EFX with Pareto optimality is always possible exactly up to n+k-1 goods. If instead each agent has two values of her own for single goods, with the same k for all, a complete EFX allocation always exists and is found in polynomial time. Four pair-demand agents can complete a partial EFX allocation into pairs so that three keep their values and the fourth keeps 3/4 of hers. Five pair-demand agents have a complete EFX allocation when each of four of them has at most one good worth more than her worst pair.

*Complexity, incentives and several valuations.* Finding an EFX and Pareto optimal allocation is NP-hard already for two positive additive agents, for whom one always exists. For two agents and rules that always return such an allocation, the best share secured to a truthful agent is 1/2 without randomization and 3/4 with it. Further chapters give the exact numbers of agents and goods for which one allocation is EF1 for two valuations of each agent at once, and complete EFX allocations when one agent is arbitrary. The polynomial-time construction for three types of goods in Chapter 18 is conditional: it uses the existence theorem of Song (arXiv:2612.43424, December 2026), an unrefereed preprint.

**Part V.** Five agents who value a bundle at the sum of its two best goods always have a complete EFX allocation, for any finite number of goods; the weights of single goods are arbitrary nonnegative numbers that may differ between agents, and ties and zeros are allowed. This answers, for five agents, a question that Byrka, Malinka and Ponitka (arXiv:2507.14957, Open Problem 6) ask for any number of agents; for six or more it remains open. The theorem does not concern ordinary additive valuations of five agents.

*EFX, efficiency and exceptions.* If every agent values all goods equally with at most one personal exception, EFX and fractional Pareto optimality are compatible, for goods and for chores; with two exceptions they need not be. For three agents, feasible lower bounds up to the maximin shares can be kept together with Pareto optimality and one half of EFX. For every number of agents from three on there are instances in which all agents can have their maximin shares, but no such allocation is EFX.

*Maximin shares.* The largest fraction of the maximin share that is compatible with fractional Pareto optimality is 1/min(n, m-n+1) for n agents and m >= n goods. An allocation with exact maximin shares always satisfies two thirds of the epistemic groupwise condition. For three agents, two of whom keep their full shares, the third can have 38/39 of hers, and in the worst case the number of agents who must miss their shares is of the order log n; these two results are conditional.

*Complexity and further questions.* To decide whether exact maximin shares and EFX are compatible is NP-complete for every fixed number of agents from three on, even if the shares are given with proofs. Further chapters treat groups of agents, mixed goods, chores with unequal entitlements, common rank valuations, and the complexity of the strong EEFX share and of the residual maximin share. Results of Chapters 58, 59, 62, 64 to 66 and 68 to 71 that are marked as conditional use theorems of other authors, most of them in preprints that are not refereed: Hosseini and Shah (Settling Ordinal Maximin Shares for Goods and Chores), Farhat (arXiv:2612.21395), Gupta and Seetharaman (arXiv:2609.15841), Cookson, Shah and Verma (arXiv:2608.06325), Li, Zhang and He (arXiv:2612.32199), Qin (arXiv:2608.30267), Gruene and Wulf (arXiv:2502.05348), Akrami, Ashuri and Mehlhorn (arXiv:2610.15437), Jin and Tao (arXiv:2507.18251), and Cohen and coauthors (arXiv:2612.28336).

Bu, He, Jin and Tao (arXiv:2612.45371, 28 December 2026) announce a proof of complete EFX for four additive agents and any number of goods. If it stands, the existence theorems for four additive agents in Parts I and II are special cases of it. The preprint is not refereed, and this text does not verify its proof. The text is not yet peer reviewed.

## Contents

- `paper/`: nine texts, each as a PDF and as one LaTeX file with its reference list inside.
  - Part I: `complete_efx_four_agents_eleven_goods_one_bounded_ratio.pdf`.
  - Part II: `efx_part2_structural_seeded_computational.pdf`. The numbers of its statements have the prefix II.
  - Part III: `efx_part3_pair_demand_frontiers_complexity.pdf`. The numbers of its statements have the prefix III.
  - Part IV: `efx_part4_pareto_efficiency_capped_demand_complexity.pdf`. Its chapters are Chapters 16 to 50, and the numbers of its statements have the prefix IV.
  - Part V: `efx_part5_pair_demand_maximin_shares_complexity.pdf`. Its chapters are Chapters 51 to 72, and the numbers of its statements have the prefix V.
  - Supplement to Part I: `supplement_two_favorites_case_proofs.pdf`, the case proofs of one result, Theorem 18.
  - Supplement to Part II: `supplement_part2_proof_notes.pdf`, the longer proof notes of Chapters 1 to 6, 9, 11 and 12, the proof details of Chapter 17, and forty-one further proof notes, N1 to N41, for Chapters 1, 2, 5 and 17.
  - Supplement to Part IV: `supplement_part4_proof_notes.pdf`, the longer proof notes of Chapters 17, 19, 29, 30, 31, 38, 42 and 49, as Notes 17.1 to 49.1.
  - Supplement to Part V: `supplement_part5_proof_notes.pdf`, the proof notes of all chapters of Part V, as Notes 51.1 to 72.52.
- `PROOF_MAP.md`: for Part I, which step of the proofs uses which earlier result, and where it is carried out; for Part II, where the proof of each chapter is and its status; for Part III, the result, the status, the results used and the program of each chapter; for Parts IV and V, the result, the status, the notes and the program of each chapter.
- `CHANGES.md`: what each version added.
- `code/`: the programs with exact computations, their input data and their saved outputs. The folder `code/ratio3_chamber/` holds the computation on which Theorem 14 rests, the folder `code/part2/` holds the files for Part II, the folder `code/part3/` those for Part III, the folder `code/part4/` those for Part IV, and the folder `code/part5/` those for Part V. Each has a README.

To rebuild a PDF, run `pdflatex` three times on its `.tex` file in `paper/`.

## Results of Part V and their status

The chapters of Part V are numbered 51 to 72, and its statements by chapter with the prefix V. Valuations are additive unless the entry says otherwise; n is the number of agents and m the number of goods.

| Chapter | Subject | Result in plain words | Status |
| --- | --- | --- | --- |
| 51 | Unanimous fairness for groups and two divisible types | Groups of agents and two types of divisible goods: the exact factor of envy-freeness for all members of all groups that is compatible with Pareto efficiency is 1/sqrt(2) if there are at least three groups and one of them has two or more members, and 1 otherwise. | proved |
| 52 | EFX and Pareto optimality with one ordinal outlier | All agents but one agree on a positive additive order of the bundles, up to ties, and the remaining agent has any strictly monotone valuation: EFX and Pareto optimality are compatible, for any number of agents and goods. | proved |
| 53 | Mixed goods: two agents, efficiency and supports | Two agents with indivisible and divisible goods: the weak form of EFX for mixed goods is always compatible with Pareto optimality. For the strong form there is an exact condition on the divisible goods that the two agents value. | proved |
| 54 | Two additive types: a sharp factor and the hardness of the exact question | Two additive valuations, one of them positive with values within a factor R: 1/R of EFX is compatible with fractional Pareto optimality, and no larger fraction in general. To decide whether an exact solution exists is NP-complete for two agents, and strongly NP-complete for two valuations that differ on two goods only. | proved |
| 55 | One personal exception for each agent: EFX and fractional efficiency | Each agent values all goods equally, with at most one personal exception: EFX and fractional Pareto optimality are compatible, for goods and for chores. With two exceptions this fails in general. | proved |
| 56 | Three agents: EFL and Pareto optimality above feasible maximin floors | Three positive additive agents: feasible lower bounds that are at most the maximin shares can be kept by an allocation that is Pareto optimal and envy-free up to one less-preferred good. It also satisfies one half of EFX for deletions of goods of positive value. | proved |
| 57 | Exact maximin shares and EFX can be incompatible | For every n >= 3 there are positive additive instances in which all agents can have their maximin shares, but no such allocation is EFX. For n >= 4 not even a positive fraction of EFX can be guaranteed next to exact shares. | proved; one example with small integers is a verified computation |
| 58 | The complexity of combining exact maximin shares with EFX | To decide whether exact maximin shares and EFX are compatible is NP-complete for every fixed n >= 3, and strongly NP-complete for variable n, even if the shares are given with proofs. Without such proofs the question is complete for the class Delta_2^P for every fixed n >= 5. | proved; the last result is conditional on Gupta and Seetharaman (arXiv:2609.15841) |
| 59 | Exact MMS can preclude any positive approximate deletion fairness | For every fixed number k of deletions and every large n there are instances in which exact maximin shares are feasible, but not together with any positive fraction of envy-freeness up to k goods. With n-2 deletions a positive fraction is always possible. | conditional on Hosseini and Shah or on Farhat (arXiv:2612.21395); the second statement is proved |
| 60 | Hereditary rank: structural and approximation frontiers | If all agents have the same weighted hereditary rank valuation, there is an exact condition on the independent sets for the compatibility of EFX and Pareto optimality for all weights. For subadditive valuations with a common order, one half of envy-freeness up to k goods is compatible with Pareto optimality, and no larger fraction is in general. | proved |
| 61 | Sharp fractional-efficiency share bounds | The largest fraction of the maximin share that is compatible with fractional Pareto optimality is 1/min(n, m-n+1) for m >= n goods. For chores the factor is 2-1/n. Ordinal shares and the AnyPrice share are treated as well. | proved |
| 62 | Common uniform rank: EF1 and fractional efficiency; partition obstruction | Each agent uses her k best goods, with a common k: EF1 and fractional Pareto optimality are compatible. With two categories of goods and separate limits this fails in general for n >= 3. | conditional on Cookson, Shah and Verma (arXiv:2608.06325); the failure is proved, with two instances by a verified computation |
| 63 | Exact complexity of joint MMS and fractional efficiency | Two agents: to decide whether exact maximin shares and fractional Pareto optimality are compatible is complete for the class Delta_2^P if the values of the agents have two different ratios, and coNP-complete if all ratios differ. | proved |
| 64 | Sharp three-agent all-but-one MMS | Three agents, two of whom receive their full maximin shares: the third can always have 38/39 of hers, and for chores at most 44/43 times her share. Neither factor can be improved. | conditional on Li, Zhang and He (arXiv:2612.32199); that 38/39 is best possible is a verified computation |
| 65 | Logarithmically many unavoidable exact MMS failures | The number of agents who must miss their maximin shares in the worst case is of the order log n. | conditional on Hosseini and Shah |
| 66 | Sharp asymptotic all-but-one MMS for chores | Chores, and all agents but one keep their exact shares: the factor for the remaining agent is of the order log n in the worst case, also with Pareto optimality. | conditional on Hosseini and Shah |
| 67 | Weighted dubious chores and exact copy frontier | Chores and unequal entitlements: the exact number of additional copies of chores for which weighted EF1 and fractional Pareto optimality can be guaranteed together with a weighted form of envy-freeness; without weighted EF1 the number is n-1. | proved |
| 68 | Sharp conditional epistemic and groupwise fairness | An allocation with exact maximin shares always satisfies two thirds of the epistemic groupwise maximin share condition. The factor is exact for all large n. | proved; that the factor is exact for large n is conditional on Hosseini and Shah or on Farhat |
| 69 | Strong EEFX share: sharp 10/17 and exact complexity | The strong EEFX share is at least 10/17 of the maximin share, and no larger fraction holds for all n. For n = 2 and n = 3 the exact fraction is 2/3. The complexity of the share is determined. | the constant 10/17 is conditional on Qin (arXiv:2608.30267), and the binary case for three or more agents on Gruene and Wulf (arXiv:2502.05348); the rest is proved |
| 70 | Exact residual maximin share complexity | The residual maximin share: for every fixed n >= 3 the comparison with a given number is coNP-complete for values in unary, and complete for the class Pi_2^P for values in binary. | the binary case is conditional on Gruene and Wulf (arXiv:2502.05348), and an approximation result on Akrami, Ashuri and Mehlhorn (arXiv:2610.15437); the rest is proved |
| 71 | Pareto optimality together with exact EGMMS for bivalued agents | Two personal values for single goods: Pareto optimality can be added to the exact epistemic groupwise maximin share condition, for all n in several cases, and for n = 3 and n = 4 with arbitrary high sets and integer ratios. | the results for three and four agents, for two ratios and for a common real ratio are conditional on Jin and Tao (arXiv:2507.18251) or on Cohen and coauthors (arXiv:2612.28336); the rest is proved |
| 72 | Complete EFX for five additive pair-demand agents | Five agents who value a bundle at the sum of its two best goods always have a complete EFX allocation, for any finite number of goods; the weights are arbitrary nonnegative numbers. Byrka, Malinka and Ponitka (arXiv:2507.14957, Open Problem 6) ask this for any number of agents; for more than five it remains open. | proved |

"Proved" means a proof in Part V or its supplement, given published results that are cited there. "Conditional" means that the proof uses a theorem of other authors that is not proved here, in most cases from a preprint that is not refereed. "Verified computation" means that a program goes through all allocations of one given instance; the programs are in `code/part5/`. The main result, Chapter 72, is neither conditional nor does it use a program. For Chapter 72 the proof is partly in the text and partly in Notes 72.1 to 72.52.

## Results of Part IV and their status

The chapters of Part IV are numbered 16 to 50, and its statements by chapter with the prefix IV. n is the number of agents and m the number of goods; every good may be the one that is removed, also a good of value zero. "Pareto optimal" compares complete allocations of whole goods, and "fractionally Pareto optimal" also allocations of fractions of goods.

| Chapter | Subject | Result in plain words | Status |
| --- | --- | --- | --- |
| 16 | Fixed-type positive approximation with integral efficiency | If the goods are of at most t types, positive additive agents have a Pareto optimal allocation that is alpha-EFX with alpha = min(1/t, 1/3)/(t+1)^2, for any number of agents and goods; 1/9 for t <= 3. | proved |
| 17 | Sharp two-surplus EFX and Pareto efficiency | For strictly monotone valuations and m <= n+2 an EFX and Pareto optimal allocation always exists, with a polynomial number of value queries. For every n >= 2 and m >= n+3 there are strictly monotone valuations, not additive, without one. | proved |
| 18 | Polynomial construction for Song's three-type theorem | For at most three types of goods and nonnegative rational additive values, a complete EFX allocation is computed in polynomial time in the number of goods. | conditional: existence and fairness are the theorem of Song (arXiv:2612.43424), an unrefereed preprint |
| 19 | Ordinal types in pair-demand and seeded charity | Valuations by the best pair, among them pair demand, with at most k different rankings: a partial EFX allocation extends without loss for anybody if at most max(0, floor(k/2) - 1) goods stay unallocated, and this number is exact. For at most three rankings all goods are allocated. | proved |
| 20 | Responsive two-tier pair-max valuations | A complete EFX allocation for any number of agents and goods when each agent has two levels of single goods and three levels of pairs of her own. | proved |
| 21 | Sharp welfare frontiers under identical capped demand | Identical k-demand agents, t = min(nk, m): every EFX allocation reaches at least the share nk/(nk + max(0, t-n-k+1)) of the largest total value, and this is sharp. EFX together with Pareto optimality is always possible exactly when t <= n+k-1; otherwise no positive factor is. | proved |
| 22 | Complexity of fair and efficient capped-demand allocations | Identical k-demand agents: the best EFX factor under Pareto optimality is computed in polynomial time for k = 2, and it is strongly NP-complete to decide whether an EFX and Pareto optimal allocation exists for every fixed k >= 3. | proved |
| 23 | Two physical types and the golden-ratio fPO bound | For two types of goods and nonnegative additive values there is a fractionally Pareto optimal allocation that is EFX up to the golden-ratio factor (sqrt(5)-1)/2, and no larger factor holds in general. | proved |
| 24 | Common maximum goods with arbitrary low stock | A complete EFX allocation for any number of agents when nk-1 goods are favorites of every agent and at most n+2 further goods are arbitrary. | proved |
| 25 | Total-search hardness with two additive agents | Two positive additive agents always have an EFX and Pareto optimal allocation; finding one is NP-hard. The same holds for finding an explicit lottery over such allocations that is envy-free in expectation. | proved |
| 26 | Two weighted rays and fractional efficiency | The golden-ratio factor of Chapter 23 holds, and is sharp, when the columns of values of the goods lie on two rays, with any weights; the allocation is computed in polynomial time. | proved |
| 27 | Weighted small ray and unit high type | An EFX and Pareto optimal allocation exists when the goods are copies of one high good and weighted goods of a second ray, each worth to every agent at most the high good. | proved |
| 28 | Exact finite-quota EF1 and Pareto efficiency | Two positive values for each agent and prescribed bundle sizes, the least s and the largest Q >= 2: the best EF1 factor under Pareto optimality among all allocations is min(1, s/(Q-1+floor((Q-1)^2/4))). | proved |
| 29 | Sharp seeded utility retention for pair demand | Four additive pair-demand agents and a partial EFX allocation into pairs: it can be completed so that three chosen agents keep their values and the fourth keeps 3/4 of hers and the value of her best single good. The factor 3/4 is sharp. | proved |
| 30 | Common primary order and arbitrary secondary refinements | An EFX and Pareto optimal allocation exists when all agents agree with one strictly monotone ranking of the bundles wherever that ranking is strict, and break its ties as they like. | proved |
| 31 | Four additive agents, seven goods and global efficiency | Four positive additive agents and seven goods have an EFX and Pareto optimal allocation. | proved |
| 32 | Monotone two-level compound valuations | A complete EFX allocation exists when each agent has at most two values for bundles of two or more goods; the values of single goods are arbitrary. | proved |
| 33 | Bilateral Pareto characterization and complexity | Two types of goods: an allocation is Pareto optimal exactly when no two agents can improve by trading, and this is checked in polynomial time. Three types, with the numbers of copies written in binary: checking Pareto optimality is coNP-complete. | proved |
| 34 | One pair-dominant host with arbitrary companions | A complete EFX allocation exists for monotone valuations that depend on the best pair, if one agent values every pair at least as much as every single good. | proved |
| 35 | Population-dependent efficiency approximation | Positive additive agents have a Pareto optimal allocation that is 1/n-EFX; constant factors hold when the number of different valuations is fixed. | proved |
| 36 | Giant-rich random markets | In a random model with enough very valuable goods and many regular goods, an EFX and Pareto optimal allocation exists with high probability, also where envy-freeness fails. | proved |
| 37 | Sharp weighted-welfare-optimal fairness | For additive k-demand agents with their own caps, the exact EFX factor that can be reached at an allocation of largest weighted total value; for equal caps and enough goods it is min(1, k/((k-1) rho)), with rho the largest ratio of two weights. | proved |
| 38 | Three surplus goods and favorite-matching deficiency | For positive additive agents and m = n+3 an EFX and Pareto optimal allocation exists when at least n-1 agents can be matched to different favorite goods. | proved |
| 39 | Fixed exceptional goods and diffuse regular stock | With k exceptional goods, and every other good worth to each agent at most theta/n of all the others, there is a Pareto optimal allocation that is alpha-EFX with alpha = 1/(k + max(1, theta/(1-theta)) + 1). | proved |
| 40 | Near-common regular values with personal exceptions | If the agents agree on the regular goods within a factor R and each has at most one exceptional good, there is a Pareto optimal allocation that is 1/(1+14R^3)-EFX. | proved |
| 41 | Disjoint-level separation and pairwise disagreement | An EFX and Pareto optimal allocation exists for strictly monotone agents when, for every two of them, the values of the bundles on which they disagree satisfy a separation condition. | proved |
| 42 | Five-agent structured pair demand | Five additive pair-demand agents have a complete EFX allocation, for any number of goods, if each of four of them has at most one good worth more than her worst pair; the fifth is unrestricted. | proved |
| 43 | Sharp atom-size fractional-efficiency frontier | If every good is worth to each agent at most theta times her proportional share, the exact factor for EFX, and for envy-freeness, under fractional Pareto optimality is max(0, 1-theta+theta/n)/(1+theta/n), together with exact EF1. | proved |
| 44 | Sharp incentive frontier under EFX and Pareto efficiency | Two positive additive agents and rules that always return an EFX and Pareto optimal allocation: for m >= 3 the best share secured to a truthful agent is 1/2 without and 3/4 with randomization. | proved |
| 45 | Market versus subjective fairness and efficiency | When the relative values of the agents differ by at most a factor R, the exact share of own envy-freeness that goes with fairness at market prices and Pareto optimality is min(1, 1/(R beta)), for a divisible cake; the corresponding statement with EF1 holds for indivisible goods. | proved |
| 46 | Exact capped-demand decision and counting | For a fixed number of additive agents and a fixed cap K, EFX allocations are decided, counted and listed in polynomial time, with exponent Kn + n^2 max(0, K-2). | proved |
| 47 | Sharp simultaneous EF1 stock frontier | Two valuations for each agent: an allocation that is EF1 for both always exists exactly when n <= 2, or m <= n, or n = 3 and m = 4. Otherwise no positive factor is possible in general. More than two valuations are also treated. | proved |
| 48 | Strong simultaneous proportionality with efficiency | With d additive valuations for each agent, a fractionally Pareto optimal allocation is found in polynomial time in which each agent, given one set of at most d further goods, has her proportional share in all d valuations; d is sharp for every n > d. | proved |
| 49 | One arbitrary monotone outlier and cutoff recognition | A complete EFX allocation exists when one agent is arbitrary and all others respect a common ranking of bundles at one cutoff value. With two arbitrary agents this fails in general. | proved |
| 50 | Uniform capped demand with personalized bivalued weights | Agents who value a bundle at the sum of its k best goods, each with two nonnegative values of her own: a complete EFX allocation is found in polynomial time, for any number of agents and goods. | proved |

"Proved" means a proof in Part IV or its supplement, given earlier results that are cited there. "Conditional" means that the proof uses a statement of an unrefereed preprint. No proof of Part IV rests on a program; the programs in `code/part4/` give examples and test small cases.

## Results of Part III and their status

The statements of Part III are numbered by chapter with the prefix III. n is the number of agents and m the number of goods; every good may be the one that is removed, also a good of value zero.

| Chapter | Subject | Result in plain words | Status |
| --- | --- | --- | --- |
| 1 | Known agents and agents whose values are unknown: one division into bundles that stays EFX for the n known agents whichever k bundles the others take | For two or more known agents with monotone values it always exists exactly when m <= n+3 for k = 1, and when m <= n+k for k >= 2; for one known agent, always. The case k = 1 was made public before, by Dugongue (14 December 2026) and Nara3544 (15 December 2026); the case k >= 2 is not in their notes. | proved |
| 2 | One agent envy-free, the other EFX | Two agents, 2k+1 goods: at least a constant times binom(2k+1,k)/k value queries for deterministic algorithms, and a constant times the square root of binom(2k+1,k)/k for randomized ones. With additive values and many agents who must be envy-free, deciding existence is strongly NP-complete, also for identical values. | proved |
| 3 | Deciding whether a fair allocation is Pareto optimal | Automatic for an envy-free allocation if the rescaled values of all agents agree outside one good; coNP-complete for two agents if they differ on two goods, and for an EFX allocation already on one good; strongly coNP-complete with many agents and two goods each. | proved |
| 4 | EFX together with fractional Pareto optimality | Exists for all positive additive values of spread at most R exactly when m <= n, or m = nq with q >= 2 and R <= q/(q-1), or R = 1. Deciding existence is strongly NP-complete for values near one another. | proved |
| 5 | Allocations that are EFX for every valuation with given rankings | Polynomial for at most two agents, NP-complete for every fixed number of at least three. If the spread is at most 2 such an allocation always exists; above 2 it can fail. | proved |
| 6 | Lotteries over complete EFX allocations | For three agents, four goods and values arbitrarily close to one another there may be no lottery over complete EFX allocations that is envy-free in expectation. Whether the statement extends to more agents is left open. | proved |
| 7 | Loss of value when a partial EFX allocation is completed | (a) Three additive agents: each loses at most her value of one unassigned good. (b) Four or more agents: no finite multiple suffices. (c) Three agents of whom two must lose nothing: no finite multiple suffices for the third. (d) For three agents the coefficient in (a) cannot be below 1/2. | (a) conditional on Theorem 9(i) and Lemma A.8(i) of Bu, He, Jin and Tao; (b) and (c) rest on a verified computation with `code/part3/efx_RETAINED_C_F_G_K_M_O_REPLICATION.py`; (d) proved |
| 8 | Two agents: incentives | Randomized rules that always return a complete EFX allocation: the share secured to a truthful agent is (2k+1)/(4k) for values with subadditivity constant k and m >= 4, which is 3/4 for additive values; deterministic rules 1/(2k). Deterministic strategyproof rules: EFX factor 1/(m-2) for m >= 4. | proved |
| 9 | Three additive agents and one agent with a monotone valuation | (a) Any monotone fourth agent: every EFX comparison holds except at most one, which holds with factor (1+sqrt(13))/6. (b) Complete EFX for a fourth agent with at most two values on nonempty bundles, for some cases with the values 0, 1, 2, and for matroid rank functions of rank at most two. (c) Complete EFX for a fourth agent whose valuation has a strictly cancelable refinement or is a matroid rank function. | (a), (b) proved, given results of the preprint of Li (2026); (c) conditional on the lemmas of Bu, He, Jin and Tao that are listed in the chapter |
| 10 | EFX and Pareto optimality at once | Two agents, m = 2k goods: such an allocation always exists and each property alone is easy, but finding both takes exactly binom(m,k) value queries in the worst case, and is NP-hard when the valuation is given as an explicit coverage function. | proved |
| 11 | Four pair-demand agents | A complete EFX allocation exists for any finite number of goods and all nonnegative weights. Partial EFX allocations can be completed without loss for at most three agents and with factor 1/2 for four; no factor above 1/2 holds for four or more. The case of five pair-demand agents without a condition is treated in Chapter 72 of Part V (Theorem V.72.1); six or more agents remain. | proved |
| 12 | Copies of the goods | The least number of copies that allows an EFX and fractionally Pareto optimal allocation is at most of order R^(n-1) for within-agent spread R and fixed n, and this order is reached. For fixed values such an allocation exists as soon as every type of good is abundant. EFX alone with enough copies was shown before by Dugongue (6 December 2026); the result here adds fractional Pareto optimality. | proved |
| 13 | Improving an EFX allocation to a Pareto optimal one | The EFX factor that can be kept, for positive additive values: 1 if n = 1, m <= n or (n,m) = (2,3); 1/2 for n = 2 and m >= 4; 0 as an infimum for n >= 3 and m >= n+1. With two types of goods it is at least 1/n. | proved |
| 14 | Pair-demand agents, any number | A complete EFX allocation exists, and is found in polynomial time for rational weights, if every agent has unit demand or pair demand and all pair-demand agents except at most two have tiered weights. No example is known here in which EFX fails without the condition. | proved |
| 15 | At most two positive values for each agent | An EFX and (integrally) Pareto optimal allocation exists. For rational values it is found in polynomial time: for m >= n, O(n^3 m^2 + n^2 m^2 log m) exact operations on numbers of O(b + log m) bits, where b is the largest bit length of a value. | proved; an independent proof of a result made public earlier the same day by Davidiuk and Ignatiev |

"Proved" means a proof in Part III, given the results named in `PROOF_MAP.md`. "Conditional" means that the proof uses statements of the preprint of Bu, He, Jin and Tao (arXiv:2612.45371), which is not refereed; the truth of its main theorem alone does not imply these results. "Verified computation" means an exact finite enumeration by a program in `code/part3/`. The other programs of that folder give examples or test small cases and are not part of a proof.

## Results of Part II and their status

The main statement for eleven goods is Theorem II.2.12: four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for at least one agent, the largest value of a single good is at most the sum of her three smallest values. *Computer-assisted.* It contains Theorems 1, 3 and 4 and Corollary 2 of Part I. Its proof rests on recorded answers of one solver, Z3, without a proof object, and uses Theorem 2 of Li (2026) for at most ten goods. Its case notes are in the supplement to Part II. The statements of Part I about a hypothetical counterexample (Lemma 6, Corollary 13, Theorem 14, Propositions 15 and 16) stay true and are used in that proof.

| Chapter | Subject | Statements | Status |
| --- | --- | --- | --- |
| 1 | Four agents, any number of goods: few low values, equal dominant goods, pivot goods | II.1.3 to II.1.9 | argument |
| 2 | Four agents, one agent whose largest value is at most the sum of her three smallest values (at most eleven goods); a common ranking (at most twelve goods); agreeing signed comparisons | II.2.2 to II.2.18, among them II.2.12, II.2.14, II.2.15 | Theorem II.2.12 computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 3 | Completion with the given bundles left in place: exact criteria and complexity | II.3.1 to II.3.4 | argument |
| 4 | Completion with enough common least-valued goods | II.4.1 to II.4.4 | argument |
| 5 | A common favorite good and personal central goods, one agent unrestricted | II.5.1, II.5.2 | argument |
| 6 | Three agents: how much utility can be retained | II.6.1, II.6.2 | argument |
| 7 | A strict pattern in every failure of completion, and conditions that exclude it | II.7.1 to II.7.6 | argument |
| 8 | Agents who agree outside a few bundles or goods; few goods left unassigned | II.8.1 to II.8.3 | argument; one example by exact enumeration |
| 9 | One agent with an unknown valuation; three binary agents | II.9.1 to II.9.6 | Theorem II.9.6 computer-assisted (finite certificate, recorded check); the others argument |
| 10 | Completion with required comparisons without envy | II.10.1, II.10.2 | argument; one example by exact enumeration |
| 11 | Two groupings of the goods, EFX under every permutation | II.11.1, II.11.2 | argument |
| 12 | Bundles of equal size: complexity and a sharp factor | II.12.1, II.12.2 | argument |
| 13 | Agents with quotas | II.13.1, II.13.2 | argument |
| 14 | One agent who accepts every bundle once she holds two or three goods | II.14.2 to II.14.4 | argument |
| 15 | A normal form for counterexamples, and exclusions at it | II.15.1 to II.15.3 | argument |
| 16 | Two monotone agents; agents with one shared valuation | II.16.2 to II.16.4 | argument |
| 17 | The largest number of goods for completion above prescribed levels | II.17.1 to II.17.4 | the bound of nine goods for three agents computer-assisted (recorded answers of one solver, no proof object); the others argument |
| 18 | Two agents: the EFX factor against the share of utility kept | II.18.1 | argument |
| 19 | Three additive agents: completion without loss at the factor 1/sqrt(2) | II.19.1 | argument; the upper bound 474469/660018 by exact enumeration of one example |
| 20 | EFX for comparisons along a graph | II.20.1, II.20.2 | argument |

"Argument" means a proof without a computation, in Part II or its supplement.

## Results of Part I and their status

The results of Part I are of three kinds.

- Proved in the paper by hand arguments: the existence results for four agents (Theorems 1, 3 and 4, Corollary 2), the completion theorems for three agents (Theorems 5, 21, 22 and 24), and the necessary conditions on counterexamples other than those named in the next two items.
- Computer-assisted: Theorem 14, with a certificate that is supplied. Propositions 15 and 16 use it.
- Proved by hand arguments with the case proofs in the supplement: Theorem 18. The supplement contains nothing else.

The theorems for three agents use results of Chaudhury, Garg and Mehlhorn (2024) and nothing from Li (2026). All results for four agents use structural results of Li (2026), a preprint that has not been refereed; `PROOF_MAP.md` says which ones. No result of Part I uses Theorem 2 of Li (2026), on at most ten goods, whose proof is partly computer-assisted.

New in Version 1.2 (N1 to N5; Theorem II.2.12 of Part II now contains the existence results N1 and N2, with a computer-assisted proof):

- N1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for one agent, the largest value of a single good is at most the sum of her two smallest values (Theorem 1). Result 1 below is a special case. *Proved in Appendix G, given Theorem 5 and structural results of Li (2026), among them his Theorem 4.*
- N2. The same holds if, for each of three agents, the largest value of a single good is at most the sum of her three smallest values (Theorem 4). For eleven goods, Kumar and Roy (2025, Theorem 3.2(ii)) give existence for three restricted agents under a condition that for additive agents implies this one, with an arbitrary monotone fourth agent. *Proved in Appendix H, given structural results of Li (2026): his Sections 2 to 5 and 7.1 with Appendices A and B.*
- N3. In a positive generic counterexample with eleven goods in which all favorite offers are pairs: it is not possible that all agents have the same favorite good and all threshold graphs have matching number at most one (Theorem 17); and if two agents have one favorite good and two have another, all four favorite offers are the pair of these two goods (Theorem 18). *Theorem 17 is proved in the paper (Section 6 and Appendix F). The proof of Theorem 18 is outlined in Section 6, and its case proofs are in the supplement. Both use results of Li (2026).*
- N4. Two further restrictions on favorite pairs whose threshold graphs have large matchings (Lemma 19, Proposition 20). *Proved in the paper, given results of Li (2026); Proposition 20 follows from Corollary 23.*
- N5. Three additive agents and at most eleven goods have a complete EFX allocation in which each agent reaches a prescribed level, at least her value of any single good, if each has three disjoint pairs of goods worth more than her level. If there is already a partial EFX allocation above the levels and the values are positive and generic, two such agents suffice (Theorems 21, 22 and 24). As a consequence, in a hypothetical counterexample with four positive generic additive agents and at most thirteen goods, no favorite pair whose thresholds exceed all goods outside it leaves two agents with three disjoint pairs above their thresholds (Corollary 23 for eleven goods, and Section 7); this is not an existence result for thirteen goods. *Proved in Appendix I, given results of Chaudhury, Garg and Mehlhorn (2024); the consequence for counterexamples also uses Theorem 4 of Li (2026).*

From Version 1.1, with the present numbers:

1. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if one agent values all goods within a factor of two of one another, or values all goods at zero (Corollary 2). *Proved in the text, given structural results of Li (2026) and results of Chaudhury, Garg and Mehlhorn (2024). For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
2. For three nonnegative additive agents and at most nine goods, every partial EFX allocation with three nonempty bundles has a complete EFX allocation in which two agents chosen in advance have at least their old utilities (Theorem 5). *Proved in the text, given results of Chaudhury, Garg and Mehlhorn (2024).*
3. In a hypothetical counterexample to Corollary 2 with eleven goods, every favorite offer of an agent other than the one with the bounded ratio has two goods (Lemma 6). *Proved in the text, given results of Li (2026).*
4. Necessary conditions, without the bounded ratio, on any counterexample with four agents, eleven goods and positive generic values (Lemma 7, Proposition 8, Corollary 9). *Proved in the text, given Theorem 5 and results of Li (2026).*
5. Four nonnegative additive agents and at most eleven goods have a complete EFX allocation if, for each of two agents, the largest value of a single good is at most twice the smallest plus the second smallest (Theorem 3, with Lemma 25). This holds in particular when both agents have ratio at most three, and it allows one good of very low value. Kumar and Roy (2025, arXiv:2507.09600v1, Theorem 3.3) give existence for two restricted agents and eleven goods under a stronger condition, with arbitrary monotone valuations for the other two agents. *Proved in the text, given structural results of Li (2026): his Sections 2 to 5 and 7.1 with Appendices A and B. For at most ten goods it is also contained in Theorem 2 of Li (2026), which the proof does not use.*
6. Necessary conditions on any counterexample with four agents, eleven goods and positive generic values: no partial EFX allocation gives two agents the values of their favorite offers at once; the goods outside a favorite offer can be packed into few bundles of low value; no five of these goods have all pairs above the threshold of the offer; and if just one agent satisfies the condition of result 5, she is the bystander in every extremal witness of the other agents (Propositions 10 and 11, Corollaries 12 and 13). *Proved in the text, given results of Li (2026); Corollary 13 uses Lemma 25.*
7. If one agent has ratio at most three, then for each of the other three agents as chooser, in a positive generic counterexample with eleven goods the envied bundle of every extremal witness is a single good, the same for all three of them (Theorem 14). *Computer-assisted, and dependent on Lemma 25 through Corollary 13: the case of a favorite offer of three goods and an envied bundle of two goods is excluded by one exact computation with a solver, for which a certificate is supplied that can be checked without that solver. This does not prove existence for one agent of ratio at most three.*
8. For the configuration that Theorem 14 leaves, conditions on the values and the intersections of the favorite offers (Propositions 15 and 16). *Proved in the text for that configuration; as statements about every counterexample with one agent of ratio at most three they rest on the computation of Theorem 14.*
9. If all favorite offers are pairs, all agents have the same favorite good, and each of the four threshold graphs has matching number exactly one, then in a positive generic counterexample with eleven goods all four graphs are stars, with two centers, each shared by two agents (Theorem 26). Theorem 17 excludes this case as well. *Proved in the text, given results of Li (2026).*

The existence results are analytical: no step of the proofs of Corollary 2 and Theorems 1, 3, 4 and 5 uses a computation. The exclusion of the chamber with |S| = 3 and |T| = 2 (Theorem 14) is computer-assisted, and Propositions 15 and 16 use it. The other structural restrictions are analytical. The other programs in `code/`, outside `code/part2/`, corroborate two sub-branches of the proof of Theorem 5 and give examples.

## Limits

Bu, He, Jin and Tao (arXiv:2612.45371, 28 December 2026) announce a proof of complete EFX for four additive agents and any number of goods. If it stands, the existence theorems for four additive agents in Parts I and II are special cases of it. The preprint is not refereed, and this text does not verify its proof.

Part I: we do not prove the eleven-good case without one of the three conditions; in particular Part I does not prove it for one agent of ratio at most three and three arbitrary agents, which is a case of Theorem II.2.12. All its results except Theorems 5, 21, 22 and 24 depend on structural results of Li (2026, arXiv:2612.36871v1), which are at present in a preprint and have not been refereed. We do not claim that any of the three conditions is the best possible. Theorem 5 keeps the utilities of two agents, not of all three and not their bundles. The results 4, 6 to 9, N3 and N4 are necessary conditions on counterexamples, not existence results. Theorem 14 excludes one selected chamber only, and it depends on the correctness of the programs in `code/ratio3_chamber/`. No proof has been formally verified.

Part II: its proofs did not have the separate readings that the proofs of Part I had. All its results on four agents, and several on three, use structural results of Li (2026). The computer-assisted statements of Chapters 2 and 17 rest on recorded answers that were not computed again for this version. They are the answers of one solver, Z3 4.13.3.0; no proof object and no answer of a second solver exists for them. Several obstructions in Part II concern a method, or a property stronger than EFX; none of them is a counterexample to EFX for additive agents.

Part III: the results marked as conditional in the table use statements of an unrefereed preprint, and those of Chapter 9 also use the unrefereed preprint of Li (2026). The result of Chapter 15 was made public earlier the same day by Davidiuk and Ignatiev. Existence for five pair-demand agents without a condition is not treated in Part III; it is Theorem V.72.1 in Chapter 72 of Part V, and six or more agents remain. For the loss of three additive agents in Chapter 7 the best coefficient is not known; it lies between 1/2 and 1 if the conditional result holds. Statements (b) and (c) of Chapter 7 depend on the correctness of one program.

Part IV: The proofs of Part IV did not have the separate readings that the proofs of Parts I and III had. Chapter 18 is conditional on an unrefereed preprint. Part IV does not decide whether four or more positive additive agents always have an EFX and Pareto optimal allocation when there are three or more surplus goods, nor whether one positive factor holds for all additive valuations. Complete EFX for pair-demand agents without a condition is not treated in Part IV for five or more agents. For five agents this is Chapter 72 of Part V (Theorem V.72.1); six or more agents remain.

Part V: The proofs of Part V did not have the separate readings that the proofs of Parts I and III had. Results of Chapters 58, 59, 62, 64 to 66 and 68 to 71 that are marked as conditional use theorems of other authors, most of them in preprints that are not refereed: Hosseini and Shah (Settling Ordinal Maximin Shares for Goods and Chores), Farhat (arXiv:2612.21395), Gupta and Seetharaman (arXiv:2609.15841), Cookson, Shah and Verma (arXiv:2608.06325), Li, Zhang and He (arXiv:2612.32199), Qin (arXiv:2608.30267), Gruene and Wulf (arXiv:2502.05348), Akrami, Ashuri and Mehlhorn (arXiv:2610.15437), Jin and Tao (arXiv:2507.18251), and Cohen and coauthors (arXiv:2612.28336). Part V does not decide whether six or more pair-demand agents, or five agents with ordinary additive valuations, always have a complete EFX allocation. Its negative results say that EFX fails together with a further condition, such as exact maximin shares or fractional Pareto optimality; none of them is an instance of additive valuations without any EFX allocation.

## How to check

The proofs are in `paper/`; `PROOF_MAP.md` shows their order. To run the computations of Part I on Linux, with Python 3.10 or later and the Z3 library `libz3.so.4`:

```
cd code
python3 verify_examples.py
python3 replay_source2_quad.py
python3 replay_sink_323.py
python3 verify_wider_scope.py
python3 verify_revision3.py
cd ratio3_chamber
python3 verify_learned.py
python3 replay_final.py
```

The output of the first five should agree with the `.log` files in `code/`. `verify_learned.py` must end with `Frozen formula byte equality: PASS`, and `replay_final.py` must report `unsat`. `verify_examples.py`, `verify_wider_scope.py`, `verify_revision3.py` and `verify_learned.py` need only the standard library and run on any system. `code/README.md` says what to change on Windows, how to run the last computation with the z3 Python package on any system (`replay_final_z3py.py`), and how to check the certificate, which does not need Z3.

The short programs of Part II need only Python and run on any system in a few seconds:

```
cd code/part2
python3 r02_signed_pattern_separator.py
python3 r08_personal_uplift_exact.py
python3 r10_base_exact.py
python3 r11_two_grouping_consensus.py
python3 r19_upper_exact.py
cd r17
python3 check_all_small_fixtures.py
python3 check_m10_fixtures.py
```

They were run again for Version 1.3, and their outputs agree with the `.log` files. `code/part2/README.md` says how to write the linear systems of Chapter 2 again, how to give them to a solver, and how to check the certificate of Chapter 9, which needs Node.

The programs of Part III need only Python and run on any system, each in less than a minute:

```
cd code/part3
python3 remaining_A_B_D_H_I_J_L_controls.py
python3 efx_RETAINED_C_F_G_K_M_O_REPLICATION.py
python3 efx_ordinal_exact_prefix_factor_checker.py
python3 efx_ordinal_N_two_arbitrary_tier_exact_fixture_checker.py
python3 O_unrestricted_same_interval_controls.py
python3 efx_O_UNRESTRICTED_EXACT_FINITE_CHECKER.py
python3 efx_O_HARMONIC_EXACT_ALGORITHM_SOURCE.py
python3 O_harmonic_bounded_deterministic_controls.py
python3 efx_personalized_harmonic_sweep.py
python3 pair_demand_nine_goods.py
```

They were run again for Version 1.4, and their outputs agree with the `.log` files. `code/part3/README.md` describes them, and the second implementation of the algorithm of Chapter 15, which needs a C++ compiler.

The programs of Part IV need only Python and run on any system, each in a few seconds:

```
cd code/part4
sh verify_all.sh
```

The four Python programs were run again for Version 1.5, and their outputs are equal to the `.log` files. `code/part4/README.md` describes them, and one search program in JavaScript that was not run again.

The programs of Part V that are written in Python run on any system, together in less than half a minute:

```
cd code/part5
sh verify_all.sh
```

They were run for this version. `code/part5/README.md` describes them, and four programs in JavaScript that were not run again; `check_instances.py` goes through the same four instances and gives the same counts.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. The proofs of Part I were then checked separately, part by part, and each part was also tested by exact computation: every case of Appendices B and C by a solver for linear arithmetic over the rationals, those of Appendix C also on random exact instances, and Theorem 5 by exhaustive enumeration for up to eight goods with small integer values and by sampling at nine goods. This led to one correction in the proof of Theorem 5 (the last step of the case with bundle sizes three, two and three), to an argument for at most ten goods that uses Appendix B in place of an earlier computer-based result, and to short steps written out in the three appendices; no statement changed, except that Lemma 7 and Corollary 9 now name their assumption of positive generic values. For Version 1.1, Theorem 3, the further restrictions on counterexamples in Section 5 and Appendix F, and the computer-assisted exclusion in Appendix E were obtained with Astra 6.3 under the author's direction. Their proofs were checked separately with Claude Fable 5.2 and Claude Opus 5.6, and the programs were run again. This check led to a proof of Theorem 3 for at most ten goods that uses no earlier computer-based result, to one case added in the proof of Theorem 26, to reasons and hypotheses written out, and to a certificate for the computation of Theorem 14 that does not rely on the solver; no statement was strengthened. For Version 1.2, Theorems 1 and 4, Sections 6 and 7 and the supplement were obtained in the same way, under the author's direction. The proofs of Theorems 1 and 4 include the case of at most ten goods and do not use an earlier computer-based result. The proof of Theorem 17 is printed in full in Appendix F, Proposition 20 is derived from Corollary 23, and the case proofs of Theorem 18 are in the supplement. For Version 1.3, Part II and its supplement were obtained with the same systems, under the author's direction. The separate checks described here are checks of the proofs of Part I: Theorems 1, 3, 4 and 5, Corollary 2, and the results of Sections 3 to 7 with their appendices. For Version 1.4, Part III was obtained with the same systems, under the author's direction. The proofs of its chapters were checked separately, chapter by chapter, and the Python programs in `code/part3/` were run again. These checks led to corrections in Part III: the example on lotteries is stated for three agents and four goods only, and its formula now has the bound one; the description of EFX allocations for more than two agents in Chapter 10 is corrected; several statements name their class of valuations exactly; the results that use the preprint of Bu, He, Jin and Tao are marked as conditional; and the running time of the algorithm of Chapter 15 is given explicitly. For Version 1.5, Part IV and its supplement were obtained with the same systems, under the author's direction. The proofs of Part IV did not have the separate readings that the proofs of Parts I and III had. The Python programs in `code/part4/` were run again. For Version 1.6, Part V and its supplement were obtained with the same systems, under the author's direction. The proofs of Part V did not have the separate readings that the proofs of Parts I and III had. The Python programs in `code/part5/` were run for this version. There is no formal proof verification. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

See the section of that name in each part.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Envy-Freeness up to Any Good with Pareto Efficiency: Sharp Thresholds, Capped Demand, and Complexity.* Version 1.6, 30 December 2026. Zenodo. https://doi.org/10.5281/zenodo.25699327 (all versions); https://github.com/tatashbar/efx-four-agents-eleven-goods-one-bounded-ratio. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
