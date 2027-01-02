#!/bin/sh
# runs the Python programs; with --js also the programs in JavaScript (needs Node)
set -eu
cd "$(dirname "$0")"
for p in welfare_floor_reductions public_ratio_coalitions near_identical_partition two_weights_selection integer_ratio_recycling common_scores_matching separable_leading_scores one_unallocated_good check_examples_ch121_127 check_examples_ch128_132 check_example_ch135 check_examples_ch136_142 fixed_core_margins seeded_pareto_and_coalitions; do echo "== $p"; python3 "$p.py"; done
echo "== weighted_ray_chores"; python3 weighted_ray_chores.py --exhaustive --compressed
echo "== goods_chores_two_rays"; python3 goods_chores_two_rays.py --exhaustive
if [ "${1:-}" = "--js" ]; then for p in favorite_floor_four_agents favorite_floor_all_sizes favorite_floor_robust demand_cap_fixed_floors demand_cap_factors eleven_good_offer seven_goods_orders seven_goods_orders_second eight_goods_short_rule eight_goods_table eight_goods_table_second eight_goods_table_third partition_matroids_certificate; do echo "== $p"; node "$p.js"; done; fi
