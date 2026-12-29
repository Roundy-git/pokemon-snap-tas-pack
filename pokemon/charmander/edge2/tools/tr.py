from photo import *
tag,I=sys.argv[1],int(sys.argv[2]); r=pickle.load(open('%s_%d.p'%(tag,I),'rb')); s=np.frombuffer(r[4],cr.SM).copy(); f=final(s,[]); Tp,pp,o,M,E=f[2]
print(tag,cr.CH.names if hasattr(cr,'CH') else s['c'].dtype.names,'Tp',Tp,'start',int(s['T'][0] if s.shape else s['T']))
P=L('tr'+tag,'/srv/bz/w/%s_%d.State'%(tag,I),50); P.inp=list(r[0]); P.lt=r[1]; q=s.copy()
print('start mons'); [print('  ',np.round(m[:4],2),m[4],round(m[5],1)) for m in mons(q[0])]
AN.setph(ct.c_double(o[1]),8); n=0; prep(P,o[1],o[2],Tp-24); last=None
while P.T()<Tp+2:
    P.step("Z")
    c=capS(P); T=int(c[0]['T'])
    if T==last: continue
    last=T; k=T-int(q['T'][0] if q.shape else q['T'])
    if k>0: AN.run(q.ctypes.data_as(ct.c_void_p),k)
    a=mons(c[0]); b=mons(q[0])
    print(T,' | '.join('%.2f/%.2f %d/%d %.0f/%.0f (%.1f,%.1f)'%(x[3]%6.283,y[3]%6.283,x[4],y[4],x[5],y[5],x[0]-y[0],x[2]-y[2]) for x,y in list(zip(a,b))),flush=True)
P.e.close()
