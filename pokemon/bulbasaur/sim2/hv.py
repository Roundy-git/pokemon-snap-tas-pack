from vs import *
for a,b,i in ((1500,1765,2),(1025,1285,0)):
    g=fake(a); w=world(g); print(a,dsc(w)[i],[(t.kind,t.state) for t in w.it if t.state>0])
    for k in range(a+1,b):
        u=LL[k-LAG]; wstep(w,bits(u[0]),u[1],u[2]); m=LOG[k][5][i]; v=w.v[i]; of=OFFW[w.c.blk]; m2=AK.get(m['an'])
        if (k-a)%19==0 or v.an!=m2: print(k,'S',round(v.x+of[0],1),round(v.y,1),round(v.z+of[1],1),v.an,round(v.at,1),'G',round(m['x'],1),round(m['y'],1),round(m['z'],1),m2,round(m['at'],1))
