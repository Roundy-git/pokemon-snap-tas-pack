from s4 import *
X=[8,9,11,12,13,15,14,13,12,11,9,8]; Y=[0,0,0,0,-8,-9,-10,-9,-8,0,0,0]; assert sum(X)==135 and sum(Y)==-44
def P6(X,Y): return [(f,-16,-16) for f in range(Zf-3,Zf)]+[q for q in nud(X,Y) if q[0]>Zf]
if __name__=='__main__':
    T={}
    for dx in(-1,0,1):
        for dy in(-1,0,1): x=X[:];y=Y[:]; x[5]+=dx; y[5]+=dy; T[f'd{dx}_{dy}']=pulse(P6(x,y))
    ph,lg=tr.run('/srv/bz/w/m2.State',S,T,'s6',t=100,movie='/srv/bz/w/m2.bk2')
    b0=(tr.view(E(r['ph'][0]))); K=list(ph); R=prun([ph[k] for k in K])
    for k,s in zip(K,R): v=tr.view(E(ph[k])); print(k,'%.3f %.3f'%((v[0]-b0[0])/-.0003125,(v[1]-b0[1])/.0001875),s['score'],s['same'],s['clr'][:3],s['tot'][:3])
    pickle.dump(ph,open('/tmp/bk/s6.p','wb'))
