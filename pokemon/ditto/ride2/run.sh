#!/bin/bash
# run.sh secs n6 n7
cd /srv/dt
for i in $(seq 1 $2); do python3 s6.py $((i+10)) $1 > s6_$((i+10)).log 2>&1 & done
for i in $(seq 1 $3); do python3 s7.py $((i+20)) $1 > s7_$((i+20)).log 2>&1 & done
wait
