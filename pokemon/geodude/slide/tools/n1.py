from r4 import *
v=sys.argv[1]; P=eval('dict(%s)'%sys.argv[2]); e=Biz('n1'+v,secs=66); t0=time.time(); r=R(e,'Hb')
ap=r.fire(P['ap'],btn='A',tmin=4100,tmax=4146,tol=.008); r.sv=[(ap+k,'N%s%d'%(v,k)) for k in (120,150)]
n=spin(r,ap+P.get('d1',230)); l=r.L[-1]; print(v,n,r.t(),[round(x,3) for x in l[1][1:]],r.th[-1],round(time.time()-t0),flush=True)
for k in(120,150): i=[j for j,x in enumerate(r.L) if x[0]>=ap+k][0]; pickle.dump((e.log[:i],ap),open('/srv/bz/j/N%s%d.p'%(v,k),'wb'))
q=[(l[0]-ap,[round(c) for c in p[2]][::2],round(p[3],2),round(p[4],1)) for l in r.L for p in l[3] if p[0]==28 and l[0]>ap]; print(' S',[x for i,x in enumerate(q) if i%16==0]); print(' items',[(l[0]-ap,[tuple(round(c) for c in p) for p in l[4]]) for l in r.L if l[0]>ap and l[4]][20::50]); print([(l[0]-ap,round(l[1][1],3),round(l[1][2],2)) for l in r.L][::40]); e.close()
