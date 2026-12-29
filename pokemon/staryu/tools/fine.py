from rs import *
from final3b import *
def job(a):
    g,L2,x=a; r=plan(D,g[4],g[5],sp,5,L2,extra1=x); return None if r is None or r[3][2]>235 else (g,r)
D=pickle.load(open('D_P3z1.p','rb')); sp=getspot(5,.0814,0)
if __name__=='__main__':
    G=[]; 
    for f in glob.glob('K_P3z1_*.p')+['oldK/K_P3z1_0.p']: G+=pickle.load(open(f,'rb'))
    G={(g[4],g[5]):g for g in G if g[4]==382}; G=sorted(G.values(),key=lambda g:-g[0])[:9]; t=time.time()
    with mp.Pool(4) as p: S=[x for x in p.map(job,[(g,L,x) for g in G for L in list(range(90,108))+list(range(192,230,2)) for x in (12,14,16)],4) if x]
    U={}
    for g,r in S: U[g[5],r[3][2],r[3][1]]=(g,r)
    S=list(U.values()); q=score([rec(r[0],r[1],g[8],g[9]) for g,r in S]); I=sorted(range(len(S)),key=lambda i:-q[i]['score']); print(len(S),round(time.time()-t),[(q[i]['score'],S[i][1][3][2],S[i][1][3][1]) for i in I[:8]],flush=True)
    V=[(a,b) for a in (-.06,-.04,-.02,0,.02,.04,.06) for b in (-.06,-.04,-.02,0,.02,.04)]; L=[(i,v) for i in I[:20] for v in V]; z=score([rec(S[i][1][0],S[i][1][1],S[i][0][8]+v[0],S[i][0][9]+v[1]) for i,v in L]); o={}
    for (i,v),s in zip(L,z):
        if i not in o or s['score']>o[i][0]: o[i]=(s['score'],v,s['clr'][:4],s['same'])
    J=sorted(o,key=lambda i:-o[i][0]); out=[]
    for i in J:
        g,r=S[i]; h=list(g); h[6]=r[3][2]; h[13],h[14],h[15]=r[0],r[1],r[3]; out.append((o[i],('K_P3z1_x',tuple(h)))); 
    for x in out[:6]: print(x[0],x[1][1][5],{k:v for k,v in x[1][1][15].items() if k in (1,2)},[round(s[3]%6.283,2) for s in x[1][1][14]],round(time.time()-t))
    pickle.dump(out,open('RF.p','wb'))
