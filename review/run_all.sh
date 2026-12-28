#!/bin/sh
# One command: sh run_all.sh   (needs g++, python3, pip install python-sat; numpy optional). About 8 minutes on 4 cores.
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o grg grg.cpp
python3 checks.py instance_26.txt            | tee checks.out
python3 sat_check.py instance_26.txt         | tee sat26.out
./grg dfs instance_26.txt                    | tee dfs26.out
./grg dfs instance_16_control.txt            | tee dfs16.out
python3 sat_check.py instance_16_control.txt | tee sat16.out
sh run_brute.sh                              | tee run_brute.out      # writes small.txt
python3 sat_check.py --small small.txt       | tee sat_small.out
python3 mutations.py                         | tee mutations.out      # DFS column: 20 s limit per instance
