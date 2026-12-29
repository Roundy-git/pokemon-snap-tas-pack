import pickle,glob,math,numpy as np,sys
sys.path.insert(0,'/tmp/sh/s'); import fol
for f in ['ra2','ra1','rb0']:
    for c,lg,o,inp,ev in pickle.load(open('/tmp/cl/st/%s.r'%f,'rb'))[:1]:
        T0=min(0,0); W={}
        for i,w in enumerate(lg): W.setdefault(w[0],(w,inp[i][1] if i<len(inp) else 0))
        N=sorted(W); print(c,'steps',len(N),'inputs',len(lg),'gaps',[(a,b) for a,b in zip(N,N[1:]) if b-a>1][:12])
        # per step dq/dl
        P=[W[n][0] for n in N]; r=[]
        for a,b in zip(P,P[1:]):
            dn=b[0]-a[0]; dq=(b[1]-a[1])/dn; dl=(b[2]-a[2])/dn; r.append((a[0],round(dq/.0015-1,3)*4,round(-dl/.005,3),round(a[3],3)))
        for x in r[195:345:10]: print(x[0],'cos %.3f sin %.3f | th_meas %.3f  true %.3f'%(x[1],x[2],x[3],math.atan2(x[2],x[1])),'stick',W[x[0]][1])
        L={}
        for w in P:
            x,z=fol.pos(w[1],w[2])
            for i in range(4):
                if i not in L and (x-fol.SP[i][0])**2+(z-fol.SP[i][1])**2+(w[5][1])**2<1e6: L[i]=w[0]
        t0=ev[1][0]-[w for w in P if w[6]==0][0][0] if any(w[6]==0 for w in P) else None
        print('sim launch',L,'real',{k:v[0]-t0 for k,v in ev.items()} if t0 else ev,'posdiff',[round(math.hypot(fol.pos(w[1],w[2])[0]-w[5][0],fol.pos(w[1],w[2])[1]-w[5][2]),1) for w in P[::60]])
