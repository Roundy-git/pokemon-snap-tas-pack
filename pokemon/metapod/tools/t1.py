from plan import *
import plan
e=Biz('t1',secs=100); e.step(); e.load('/srv/st/H0.State'); e.c={}
I=[(0x10,0,0)]*10+[(0x10,60,0)]*3+[(0x10,0,0)]*9+[(0x11,0,0)]+[(0x10,0,0)]*25+[(0x10,0,50)]*7+[(0x10,30,0)]*20+[(0x10,0,0)]*20+[(0x4010,0,0)]+[(0x10,0,0)]*30
def nm(b): return ' '.join(k for k,v in dict(A=0x8000,B=0x4000,Z=0x2000,R=0x10,C_Up=8,C_Down=4,C_Left=2,C_Right=1).items() if b&v)
G=[]
for b,x,y in I: e.step(nm(b),x,y); c=raw(e); G.append((c['T'],c['p'],*view(c['eye'],c['at']),[e.rf(0x80382C1C+4*i) for i in range(3)],len(items(e))))
e.close()
for sh in (-2,-1,0,1,2,3):
    z=plan._H0(); z=cpy(z); out=[]
    # state H0 corresponds to n-skip steps
    S=[]; J=([(0x10,0,0)]*sh+I) if sh>=0 else I[-sh:]
    for u in J: k=co.step(z,*u); S.append((z.m,*view(z.eye[:],z.at[:]),k))
    # match every game frame to a sim step by p and view
    er=[min(((abs(g[1]-s[0])*50+abs(wr(g[2]-s[1]))+abs(g[3]-s[2])),i-n) for i,s in enumerate(S) if abs(i-n)<6) for n,g in enumerate(G)]
    print(sh,'max err %.4f'%max(a for a,_ in er),'bad',sum(a>1e-3 for a,_ in er),[b for a,b in er][:130:4])
