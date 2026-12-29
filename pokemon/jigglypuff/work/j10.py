import sys; sys.argv=['x','rec_b4.p','b4','0']
from j8 import *
Q=mons(R[4980][-1])
def one(m):
    e=eyeT(m,4980); s,mt=compose('cave',4,Q,e); o=[]
    for y in np.arange(-1.40,-1.22,.003):
        for p in np.arange(-.030,.012,.003):
            r=fast(s,e,at_of(e,y,p),mt)
            if r.idx==0 and r.framed and r.total>=6570: o.append((r.total,round(y,4),round(p,4),tuple(r.clr[:3])))
    return m,o
if __name__=='__main__':
    with Pool(4) as P: X=P.map(one,np.arange(.376,.408,.0008))
    for m,o in X:
        g=[a for a in o if a[0]>=6580]; print(round(m,4),len(o),len(g),max([a[0] for a in o],default=0),(np.mean([a[1] for a in g]).round(3),np.mean([a[2] for a in g]).round(3),g[0][3]) if g else '')
