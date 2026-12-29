from ai import *
K,PH=pickle.load(open('q8_%s.p'%sys.argv[1],'rb')); X=[p for (d,T),p in zip(K,PH) if d==9][0]
if math.dist(struct.unpack('>3f',X[0x28:0x34]),FXP)>1: X=X[:0x20]+X[0x38:0x50]+X[0x20:0x38]+X[0x50:]
def fx(p,y,pt):
    sl=[p[0x20+24*i:0x38+24*i] for i in range(12)]; sl[0],sl[1]=sl[1],sl[0]; E=look(p)[0]
    return p[:8]+struct.pack('>6f',*E,E[0]+20*math.cos(pt)*math.sin(y),E[1]+20*math.sin(pt),E[2]+20*math.cos(pt)*math.cos(y))+b''.join(sl)+p[0x20+24*12:]
D=struct.unpack('>I5f',X[0x38:0x50]); F=struct.unpack('>I5f',X[0x20:0x38]); E=look(X)[0]; print([round(v,2) for v in E],D[1:],F[1:])
def g(a):
    y,=a; s0,s1=ki(0,D[1]),ki(2,F[1]); return [(sc(E,y,p,D[2:],F[5],s0,s1),y,p) for p in np.arange(-.03,.09,.004)]
if __name__=='__main__':
    R=[z for r in mp.Pool(4).map(g,[(y,) for y in np.arange(-.18,-.12,.002)]) for z in r]; R.sort(key=lambda z:-z[0][0])
    print([(round(a[0]),a[2][3],a[2][8],round(y,3),round(p,3)) for a,y,p in R[:20]])
    Q=R[:60]; r=prun([fx(X,y,p) for _,y,p in Q],n=3)
    for (a,y,p),s in sorted(zip(Q,r),key=lambda z:-z[1]['score'])[:20]: print(s['score'],s['same'],s['clr'][:2],round(y,3),round(p,3),round(a[0]))
    if len(sys.argv)>2:
        G=[(y,p) for y in np.arange(-.1645,-.157,.0005) for p in np.arange(.02,.08,.003)]; r=prun([fx(X,y,p) for y,p in G],n=4); d=dict(zip(G,r))
        print([round(p,3) for p in np.arange(.02,.08,.003)])
        for y in np.arange(-.1645,-.157,.0005): print(round(y,4),[d[y,p]['score'] for p in np.arange(.02,.08,.003)])
