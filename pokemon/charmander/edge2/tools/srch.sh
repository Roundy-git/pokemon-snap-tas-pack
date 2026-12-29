#!/bin/bash
# srch.sh TAG I MINS SEED : search on from a real state (rn.py), result in TAG_I.pool
cd /tmp/r; python3 - $1 $2 <<'P'
import sys,pickle
t='%s_%s'%(sys.argv[1],sys.argv[2]); r=pickle.load(open(t+'.p','rb')); inp,lt,plan,w,sb=r[:5]; pickle.dump((sb,0,0),open(t+'.st','wb')); pickle.dump([(w,plan)],open(t+'.sd','wb')); open(t+'.lo','w').write(str(lt+47))
P
cp $1_$2.pool $1_$2.pl0 2>/dev/null || cp $1_$2.sd $1_$2.pl0
LO=$(cat $1_$2.lo) python3 rn.py $1_$2.st $4 $1_$2.pool $3 $1_$2.pl0 | tail -n 1
