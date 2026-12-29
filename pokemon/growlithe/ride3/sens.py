from aim import *
tag=sys.argv[1]; X=pickle.load(open('PH_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%tag,'rb').read()); back=int(open('st/back_%s'%tag).read()); w.nrand=0
rec=X[0][0]; e,at,*_=view_of(rec); e=tuple(map(float,e)); G_=mons_of(rec); z=cpw(w); p=z
for t in range(back): p=cpw(z); wstep(z,0x2000 if t>5 else 0,0,0)
S={v.an:v for v in z.v}; y=math.atan2(at[0]-e[0],at[2]-e[2]); pt=math.asin((at[1]-e[1])/20)
def sc(over,e_=e,best=False):
    M=[]
    for q in G_:
        v=S.get(q['anim']); use=q['anim'] in over and v is not None; M.append(dict(id=58,anim=q['anim'],time=float(rt(q['anim'],v.at if use else q['time'])),pose=q['pose'],pos=(v.x,v.y,v.z) if use else q['pos'],yaw=v.yaw if use else q['yaw']))
    s,m=compose('volcano',5,M,e_); f=lambda dy,dp:fast(s,e_,at_of(e_,y+dy,pt+dp),m); r=f(0,0); b=max((f(i*.006,j*.012).total,i,j) for i in range(-6,7) for j in range(-4,5)); return r.total,r.clr[:3],r.tot[:3],'best aim',b
for o in ((),(6,),(3,),(5,),(3,5),(6,3),(6,3,5)): print('from the plan:',o,*sc(o))
print('plan with its own eye',sc((3,5,6),tuple(p.c.eye)))
