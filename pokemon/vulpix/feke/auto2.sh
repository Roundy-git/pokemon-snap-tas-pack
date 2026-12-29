#!/bin/bash
cd /srv/v; c=$1; end=$2; n=0
while [ $(date +%s) -lt $end ]; do n=$((n+1)); r=$((end-$(date +%s)))
 if [ $c = 0 ]; then PT=.35 PN=.95 NN="(2,4)" python3 f/vk.py w_K2.wb $((n+9000)) 5 WA >> an$c.log 2>&1; PT=.35 PN=.95 NN="(2,4)" python3 f/vk.py w_K1.wb $((n+9100)) 5 VK1 >> an$c.log 2>&1
 elif [ $c = 3 ]; then python3 f3/fam.py w_K1.wb 'VK1_05[4-9]*' $((n*10+c)) 600 FK1 >> an$c.log 2>&1
 else python3 f3/fam.py w_S2.wb 'WA_05[5-9]*,TK2_05*' $((n*10+c)) 600 FK2 >> an$c.log 2>&1; fi; sleep 1
done
