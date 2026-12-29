#!/bin/bash
# stage.sh TAG I MINS SEED [extra seed pools]: search the rest of the plan from the real state TAG_I
cd /tmp/r; python3 - $1 $2 <<'P'
import sys,pickle; sys.path.insert(0,'/tmp/r')
t='%s_%s'%(sys.argv[1],sys.argv[2]); inp,lt,plan,w,sb=pickle.load(open(t+'.p','rb')); pickle.dump((sb,0,0),open(t+'.st','wb')); pickle.dump([(w,plan)],open(t+'.sd','wb')); open(t+'.lo','w').write(str(lt+47))
P
LO=$(cat $1_$2.lo) setsid nohup python3 rn.py $1_$2.st $4 $1_$2.pool $3 $1_$2.sd "${@:5}" > $1_$2.log 2>&1 < /dev/null &
