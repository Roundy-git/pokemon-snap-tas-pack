from real import *; import glob
for f in sorted(glob.glob('pool/*.p'))[:3]:
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],r[2],r[3]); e=z.c.eye; q=lambda x,z_:(round(math.hypot(x-e[0],z_-e[2])),round(math.atan2(x-e[0],z_-e[2]),2))
    print(f,r[1:4],geo(z)[0],[q(v.x,v.z)+(round(v.at,1),v.tg) for v in z.v],'apples',[(z.id[k],i.state,round(i.rest))+q(i.pos[0],i.pos[2]) for k,i in enumerate(z.it) if i.state])
