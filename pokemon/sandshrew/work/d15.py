from aims import *
w=ldb(open('st/h_7.wb','rb').read()); w.nrand=0
for af in ('aimt_h1.p','aimu_h4.p'):
    S=pickle.load(open(af,'rb'))['S']; H=[cpw(w)]+runs(w,S); k=min(i for i,u in enumerate(S) if u[0]&0x2000); print(af,k,[(S[i][1:],H[i+1].c.rx,H[i+1].c.ry,round(H[i+1].c.ax,3),round(H[i+1].c.ay,3)) for i in range(max(0,k-6),k+1)])
    for d in range(-12,13,1):
        z=cpw(H[k]); z.c.rx+=d; X=runs(z,S[k:k+10]); a=X[-1]; b=H[k+10]; q=angles(tuple(a.c.eye),tuple(a.c.at)); r=angles(tuple(b.c.eye),tuple(b.c.at)); print(d,'%.4f %.4f'%(q[0]-r[0],q[1]-r[1]),end=' | ')
    print()
