#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 finite_controls.py
python3 o46_k_demand_exact.py
python3 replicate_O47_first_surplus.py
python3 o50_bivalued_cap.py
