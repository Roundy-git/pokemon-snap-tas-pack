from ride import *
import sys
w=ldb(open('st/c0.wb','rb').read()); yb(.9,-1)
print(w.c.m,w.c.di,w.c.cp,w.c.thr)
for sd in range(int(sys.argv[1]),12,4):
    L,i=snapb(w,2,.27081,70,secs=9,seed=sd,cset=2,tol=-1); z=cpw(w); 
    for u in L[:-1]:
        p=(z.c.pitch,z.c.yaw,z.c.rx,z.c.ry,z.c.di,z.c.m); wstep(z,*u)
    P=(C.c_float*1200)(); 
    print(len(L),[round(x,3) for x in p],'vel',[round(x) for x in z.c.vel],[ (round(t.pos[0]),round(t.vel[0]),round(t.vel[1]),round(t.vel[2])) for t in z.it if t.state==1])
    b=9e9
    for q in range(60):
        t=[t for t in z.it if t.state==1]
        if not t: break
        t=t[0]; b=min(b,(math.dist(t.pos[:],(3001.8,342,720)),q,[round(x) for x in t.pos])) if b!=9e9 else (math.dist(t.pos[:],(3001.8,342,720)),q,[round(x) for x in t.pos]); wstep(z,0,0,0)
    print('   closest',b)
