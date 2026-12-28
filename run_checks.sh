#!/bin/sh
# One command: sh run_checks.sh   (needs python3 and: pip install python-sat). About 2 to 5 minutes.
set -e
cd "$(dirname "$0")"
python3 build_instance.py | diff - instance_26.txt && echo "instance_26.txt rebuilt identically"
python3 check_euclidean.py instance_26.txt        # expected: positive definite, 25 positive pivots
python3 check_euclidean.py instance_21.txt        # expected: positive definite, 20 positive pivots
python3 pentagon.py                               # expected: pure NE: 0
python3 verify_no_ne.py instance_26.txt           # expected: NO PURE NASH EQUILIBRIUM ... n=26
python3 verify_no_ne.py instance_21.txt           # expected: NO PURE NASH EQUILIBRIUM ... n=21
