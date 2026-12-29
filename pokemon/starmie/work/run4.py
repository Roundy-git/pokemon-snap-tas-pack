import real,lib,sys
from real import *
EY0=np.load('EY.npy'); cells=np.array(sorted({tuple(int(round(x/100.)*100) for x in e-OFF6) for e in EY0}),float)
_t=lib.terrain
def tn(l,b,eye): return _t(l,b,tuple(cells[np.linalg.norm(cells-np.asarray(eye,float),axis=1).argmin()]))
lib.terrain=tn
g=np.random.default_rng(0); B=pickle.load(open('res_c.p','rb'))+pickle.load(open('res_a.p','rb'))[:4]
pts=[EY0]; 
for _ in range(6): pts.append(EY0+np.c_[g.uniform(-300,300,len(EY0)),g.uniform(-20,20,len(EY0)),g.uniform(-300,300,len(EY0))])
EY=np.concatenate(pts); real.T0=20
def go(i): real.INIT=(B[i][0],*B[i][1:6]); return real.opt((EY,B[i][1],B[i][2],80,7+i,0))
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p: Q=p.map(go,[0,1,2,4],1)
    pickle.dump((EY,Q),open('res_off.p','wb'))
    for r in Q: print(r[0],EY[r[1]].round(),'off road',int(np.linalg.norm(EY0-EY[r[1]],axis=1).min()),r[2])
