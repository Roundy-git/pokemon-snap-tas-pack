i=0
for a in $1; do IFS=: read D K Q <<< $a; (sed "s/mp.Pool(4)/mp.Pool(1)/;s/range(S,S+4)/range(S,S+2)/" pl.py > plx_$i.py; DW=$D PK=$K QW=$Q SC=${2:-36} timeout 95 python3 plx_$i.py $((i*10+7)) $3_$i > /tmp/$3_$i.txt 2>&1) & i=$((i+1)); done; wait
for f in /tmp/$3_?.txt; do sed -n '3,4p' $f; done
