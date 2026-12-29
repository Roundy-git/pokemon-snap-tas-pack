#!/bin/bash
# cut.sh plan tag k : ride a plan until its first k actions are done, make a new start there, polish the rest from the real state
cd /srv/dt; S=$(python3 - "$1" "$3" <<'P'
import sys; sys.path.insert(0,'/srv/dt')
f,k=sys.argv[1],int(sys.argv[2]); sys.argv=['x']
from sr2 import *
n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); print(len(steps(w,o[1][:k],0,0)[0])+1)
P
); timeout 100 python3 r4.py $1 $2 -$S 2>&1 | cut -c1-300 | tail -4; i=$(ls -t sp/$2_*.wb | head -1); i=$(basename $i .wb); python3 nx.py $1 $i $3 0 | tail -1 | cut -c1-500; echo START $i
