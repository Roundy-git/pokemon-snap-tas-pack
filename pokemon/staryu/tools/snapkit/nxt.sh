# src best newstate steps : lock + watch, print stand point and best next target
timeout 60 python3 mk.py $1 $2 $3; timeout 60 python3 w1.py $3 $4 > w$3.txt; awk 'NR%2==0' w$3.txt | tail -5
S=$(tail -1 w$3.txt | grep -o '\[[-0-9]*, [-0-9]*\]' | head -1)
python3 -c "
import math;s=$S;t=(${5:-6200},${6:--5920});d=math.dist(s,t);k=min(1,581/d);print('S',str(s).replace(' ',''),'T',round(s[0]+(t[0]-s[0])*k),round(s[1]+(t[1]-s[1])*k),'left',round(d))" | tee t$3
