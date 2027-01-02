#!/bin/sh
# runs the Python programs
set -eu
cd "$(dirname "$0")"
for p in capped_demand_examples seed_block_widths five_agents_and_blocks_examples check_examples_ch156; do echo "== $p"; python3 "$p.py"; done
