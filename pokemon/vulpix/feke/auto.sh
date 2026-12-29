#!/bin/bash
# auto.sh core end : cores 0,1 look for new rides, cores 2,3 tune them exactly and solve the last ball
cd /srv/v; c=$1; end=$2; n=0; W=(K2 K1 K2 Q3); T=(WA VK1 WA VQ3); N=("(3,4)" "(3,5)" "(2,4)" "(2,4)")
while [ $(date +%s) -lt $end ]; do n=$((n+1)); i=$(((n+c)%4)); w=${W[$i]}; t=${T[$i]}
 if [ $c -lt 2 ]; then PT=.45 PN=.85 NN=${N[$i]} python3 f/vk.py w_$w.wb $((n*10+c+1000)) 4 $t >> au$c.log 2>&1
 else python3 f/rpf.py w_$w.wb "${t}_05*" $((n*10+c)) 260 T$w >> au$c.log 2>&1; ls pool | grep -E "^T${w}_057[5-9]|^T${w}_05[89]" > /dev/null && [ $((n%3)) = 0 ] && NF=3 python3 f/hit.py w_$w.wb "T${w}_05[78]*" 60 $((n*10+c)) H$w >> au$c.log 2>&1; fi
done
