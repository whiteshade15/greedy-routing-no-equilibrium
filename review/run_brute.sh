#!/bin/sh
# Reviewer's brute-force cross-check of Lemma 1 (definition vs local characterisation vs DFS checker). ~4 min on 4 cores.
cd "$(dirname "$0")"; g++ -O2 -std=c++17 -o grg grg.cpp
rm -f small.txt
./grg brute 4 0 500 101 0 small.txt
./grg brute 4 3 500 102 0 small.txt
./grg brute 4 2 500 103 0 small.txt
./grg brute 4 3 500 104 1 small.txt
./grg brute 5 0 150 105 0 small.txt
./grg brute 5 4 150 106 0 small.txt
./grg brute 5 2 150 107 0 small.txt
./grg brute 5 3 150 108 1 small.txt
(./grg brute 6 0 5 109 0 > b6a.out) & (./grg brute 6 4 5 110 0 > b6b.out) & (./grg brute 6 3 5 111 1 > b6c.out) & wait
cat b6a.out b6b.out b6c.out
