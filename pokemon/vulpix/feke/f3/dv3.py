from take import *
st_,f,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); L,zs=lst(w,d['acts'],d['S']); g=G('dv'); g.load(st_); z=cpw(w); i=0
while i<b:
    n=g.step(bn(L[i][0]),L[i][1],L[i][2])
    for _ in range(n): wstep(z,*L[i])
    i+=n; of=OFFW[g.z.blk]
    E=[math.hypot(m['x']-of[0]-v.x,m['z']-of[1]-v.z) for m,v in zip(g.mons(),z.v)]
    if n==0 and i>=a: print([round(x,1) for x in E],i,n,' | '.join('%.1f %.1f %.2f %s %.1f %x // %.1f %.1f %.2f %s %.1f'%(m['x']-of[0],m['z']-of[1],m['yaw'],ANN[m['an']][:3],m['at'],m['tg']&0xffff,v.x,v.z,v.yaw,SN[v.st],v.at) for m,v in zip(g.mons(),z.v)))
print([(t['id'],[round(x,1) for x in t['p']]) for t in g.items()],[(z.it[k].kind,[round(x,1) for x in z.it[k].pos]) for k in range(8)]); g.e.close()
