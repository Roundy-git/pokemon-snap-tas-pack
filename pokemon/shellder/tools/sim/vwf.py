import sys; A0=sys.argv; exec(open('vw.py').read().split("if __name__")[0])
for t in A0[1:]:
    b=pickle.load(open('/tmp/cl/st/live_%s.x'%t,'rb'))['b']; y0,p0=getv(b); G=[(i*.003,j*.004) for i in range(-6,7) for j in range(-5,6)]; R=prun([setv(b,y0+a,p0+c) for a,c in G],n=1); D={g:s['score'] for g,s in zip(G,R)}
    nb=lambda g:sum(D.get((g[0]+a*.003,g[1]+c*.004),D.get(g)) for a in(-1,0,1) for c in (-1,0,1))/9
    I={(i,j):D[(i*.003,j*.004)] for i in range(-6,7) for j in range(-5,6)}; O=sorted([(v,round(np_:=sum(I.get((i+a,j+c),5000) for a in(-1,0,1) for c in(-1,0,1))/9),round(i*.003,3),round(j*.004,3)) for (i,j),v in I.items()],reverse=True); print(t,'now',D[(0,0)],'(score, mean around, dyaw, dpitch)',O[:7])
