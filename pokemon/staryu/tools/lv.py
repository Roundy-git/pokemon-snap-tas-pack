import sys
from live import *
from bot import *
t,iv=sys.argv[1],eval(sys.argv[2]); e=Biz('lv'+t+sys.argv[3],secs=100); e.step(); e.load('/srv/bz/w/%s.State'%t); [e.step('Z') for _ in range(3)]; y0=None; r=[]
for i in range(330):
    e.step('Z '+('R' if any(a<=i<b for a,b in iv) else '')); 
    if i%5: continue
    for q in pokes(e,(120,)):
        if q['beh'] in (1,2): r.append((q['beh'],i,round(q['y']),q['at']))
for b in (1,2):
    z=[x for x in r if x[0]==b]; g=next((x for x in z if abs(x[2]-z[0][2])>60),None); print(t,iv,b,'first',z[0],'leaves',g,st(e)['T'])
e.close()
