#!/bin/sh
# the quick programs of Part VI; "sh verify_all.sh --full" runs the slow one too
set -eu
cd "$(dirname "$0")"
for f in hidden_choice_menus three_level_goods_check chore_band_rounds pair_demand_seven_or_more_parameters pair_demand_seven_eight_agents small_profiles_enumeration; do python3 -I -B $f.py; done
if [ "${1:-}" = "--full" ]; then python3 -I -B chores_partition_reduction.py; fi
