#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 three_agent_all_but_one_chores.py
python3 check_instances.py
