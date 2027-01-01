#!/bin/sh
# runs the three Python programs; with --js also the programs in JavaScript (needs Node)
set -eu
cd "$(dirname "$0")"
for p in seed_completion_pareto_example transversal_completion hidden_choice_reduction_examples; do echo "== $p"; python3 "$p.py"; done
if [ "${1:-}" = "--js" ]; then for p in hidden_choice_two_types seed_three_pairs seed_three_pairs_details floors_three_and_four_agents designated_agent_examples; do echo "== $p"; node "$p.js"; done; fi
