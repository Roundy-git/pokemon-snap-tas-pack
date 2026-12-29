import sys; AV=sys.argv; sys.argv=['x','/tmp/sy/s9a.p']
exec(open('/tmp/w/emu/rf.py').read().split("def top")[0])
F=AV[1]; J=[int(x) for x in AV[2].split(',')]
for n in J:
    T=pickle.load(open(F,'rb'))
    if n>=len(T): continue
    p=T[n][-1][:0x3a0]; v=np.array(struct.unpack('>6f',p[8:32])); e=v[:3]; t,x,y,z,yw=struct.unpack('>5f',p[0x24:0x38]); k=round(t/.65); D0=np.array([x,y,z]); c=D0+[0,95,0]-e; b=np.array([math.atan2(c[0],c[2]),math.asin(c[1]/np.linalg.norm(c))]); d=v[3:]-e; a0=np.array([math.atan2(d[0],d[2]),math.asin(d[1]/20)])
    ix,iy=np.meshgrid(np.arange(-80,81,2),np.arange(-60,240,3),indexing='ij'); A=a0+np.stack([ix.ravel()*.0003125,iy.ravel()*.0001875],1); A=A[((A-b)[:,0]>-.03)&((A-b)[:,0]<.02)&((A-b)[:,1]<-.02)]
    q=np.zeros((len(A),7)); q[:,:3]=e; q[:,3:5]=A; q[:,5]=k; q[:,6]=yw; o=evn(q,D0); s,_=score(o); i=np.argsort(-s*10000.-o[:,3])[:260]
    R=[setf(p,8,*e,*(e+20*np.array([math.cos(P)*math.sin(Y),math.sin(P),math.cos(P)*math.cos(Y)]))) for Y,P in A[i]]; r=prun(R,n=1) if 'n' in prun.__code__.co_varnames else prun(R)
    w=[j for j in range(len(R)) if r[j]['score']>=4600]; m=max(range(len(R)),key=lambda j:(r[j]['score'],r[j]['clr'][0])); print(F[-5:-2],n,e.round(1),len(A),'n4600',len(w),[(((A[i[j]]-a0)/[.0003125,.0001875]).round().astype(int).tolist(),(A[i[j]]-b).round(4).tolist(),r[j]['clr'][0],r[j]['tot'][0]) for j in (w[:5] or [m])],flush=True)
