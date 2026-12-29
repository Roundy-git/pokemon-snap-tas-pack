import sys; sys.argv=['x','1','1']; sys.path[:0]=['/srv/lp','/tmp/w/emu']
from act3 import *
import act3; O=[]
def sprun(L,n):
    for _ in range(6):
        try: return prun(L,n=n)
        except Exception as x: print('retry',str(x)[-60:],flush=True); time.sleep(2)
t=time.time(); act3.FY=FY={k:fy(k) for k in KS}
K=[k for k in KS if 98.4<=lapt(REC[k])[0]<=101.6 and 50<struct.unpack('>f',REC[k][8:12])[0]<100]; K.sort(key=lambda k:abs(struct.unpack('>f',REC[k][8:12])[0]-74)); print(len(K),flush=True)
for k in K:
    Q=list({snap((k,a0*UY,b0*UP)) for a0 in range(int(-.306/UY),int(-.268/UY)) for b0 in range(int(.0055/UP),int(.0105/UP))}); R=[]
    for i in range(0,len(Q),1600):
        S=Q[i:i+1600]; R+=[(r['score'],r['same'],q) for q,r in zip(S,sprun([mod(REC[q[0]],FY[q[0]][0]+q[1],q[2]) for q in S],n=4))]
    R.sort(key=lambda r:-r[0]); O+=R[:25]; print(k,len(Q),round(struct.unpack('>f',REC[k][8:12])[0],1),lapt(REC[k])[0],[r[0] for r in R[:6]],round(time.time()-t),flush=True); pickle.dump(O,open('grid.p','wb'))
