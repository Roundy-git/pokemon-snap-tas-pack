#!/bin/bash
# sweep.sh MINS TAGS.. : search each state with the corrected simulator
m=$1; shift
for t in "$@"; do lt=$(python3 -c "import pickle;print(int(pickle.load(open('$t.p','rb'))[1]))"); python3 rr.py $t.st 3 N_$t.pool $m > nr_$t.txt 2>&1; done
