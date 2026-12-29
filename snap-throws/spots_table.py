# lists every snap spot in a track section: python3 spots_table.py   (env COURSE, BLK, MLO, MHI)
from snaplib import *
for r in sorted(SP[1]+SP[2],key=lambda r:r['m']):
    a=[]
    for cp in (.25,.5,.75):
        E,Q,PV=snap(r,cp); far=0
        for y in np.arange(0,6.28,.4):
            q=land(E,[50*math.cos(.6)*math.sin(y)+PV[0],50*math.sin(.6)+PV[1],50*math.cos(.6)*math.cos(y)+PV[2]])
            if q: far=max(far,math.hypot(q[0]-E[0],q[1]-E[2]))
        a.append('side %.2f: extra (%d,%d), up to %d away'%(cp,PV[0],PV[2],far))
    print('%.4f:%d:%d'%(r['m'],r['j'],r['lv']),'|',' | '.join(a),flush=True)
