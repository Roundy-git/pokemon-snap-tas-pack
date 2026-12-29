#!/bin/bash
# ride.sh TAG I END SECS : throw apple after apple for real (climb7), replan the rest from each real result (cont4). States TAG_(I+1)...
cd /tmp/r; . ./env.sh; T=$1
for ((i=$2;i<$3;i++)); do
  for k in 1 2 3; do timeout $(( $4 + 60 )) python3 climb7.py $T $i X$T$i $4 $k 0 > rd_$T${i}_$k.log 2>&1 & done; wait
  grep -h TOP rd_$T${i}_?.log | sed "s/^/apple $((i+1)): /" | cut -c1-230
  timeout 150 python3 cont4.py ${T}_$i "c7_X$T${i}_*.p" $T 2 2>&1 | cut -c1-300
  j=$((i+1)); cp ${T}0_$j.p ${T}_$j.p; cp ${T}0_$j.pool ${T}_$j.pool; cp /srv/bz/w/${T}0_$j.State /srv/bz/w/${T}_$j.State
done
