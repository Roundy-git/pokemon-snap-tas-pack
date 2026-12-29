from s2 import *
from oracle import prun
SF=[2025,2026,2028,2029,2031,2032,2034,2035,2036,2037,2039,2040]; X=[8,9,11,12,13,15,15,13,12,11,9,8]; Y=[-8,-8,-8,-8,-8,-9,-9,-8,-8,-8,-8,-8]
assert sum(X)==136 and sum(Y)==-98
def nud(X,Y,SF=SF):
    p=[(f,-16,0) for f in range(Zf-3,Zf)]
    for f in range(SF[0],SF[-1]+1):
        j=min(range(len(SF)),key=lambda j:(abs(SF[j]-f),j)); p.append((f,X[j],Y[j]))
    return p
if __name__=='__main__':
    T={}
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            x=X[:];y=Y[:]; x[5]+=dx; y[5]+=dy; T[f'd{dx}_{dy}']=pulse(nud(x,y))
    ph,lg=tr.run('/srv/bz/w/m2.State',S,T,'s4',t=100,movie='/srv/bz/w/m2.bk2')
    b0=(tr.view(E(r['ph'][0]))); K=list(ph); R=prun([ph[k] for k in K])
    for k,s in zip(K,R): v=tr.view(E(ph[k])); print(k,'%.3f %.3f'%((v[0]-b0[0])/-.0003125,(v[1]-b0[1])/.0001875),s['score'],s['same'],s['clr'][:3],s['tot'][:3])
