import sys
from full import *
import collections
SG=[math.sin(a) for a in (0,1)]
C2=collections.Counter()
def bump(S):
    e=S.z.eye
    return any(S.m.s[k]!='H' and S.m.y[k]<140 and math.hypot(e[0]-PX[k][0],e[2]-PX[k][1])<67 for k in range(4))
def relyaw(S): return round(wr(S.z.dir)/(math.pi/2))%4      # which way the view is turned: 0 front
def chain():
    S=Sim(); dashto(S,rng.uniform(.237,.36) if rng.random()<.5 else .237); o=[(0,2,1),(2,0,1),(2,1,0),(0,1,2),(1,0,2),(1,2,0)][rng.choice([0,0,1,1,2,3,4,5])]
    for i,k in enumerate(o+(3,)):
        w=rng.choice([0,0,rng.randrange(0,60),rng.randrange(0,140)]); b=rng.choice([R,R,0])
        for _ in range(w):
            S.step(b)
            if bump(S): return None
        d=S.z.di; e=S.z.eye; h=S.z.rot[1]
        # turns that bring the target nearest to straight ahead
        tz=math.atan2(CX[k][0]-e[0],CX[k][1]-e[2]); cur=view(S.z.eye[:],S.z.at[:])[0]-S.z.yaw if 0 else S.yaw()[0]; q=round(wr(tz-cur)/(math.pi/2)); 
        opts={0:[()],1:[(CL,),()],-1:[(CR,),()],2:[(CR,CR),(CL,CL)],-2:[(CR,CR),(CL,CL)]}[q]; seq=rng.choice(opts); bb=rng.choice([R,R,0])
        v,S2,x=aimthrow(S,k,seq,rng.randrange(40,60),bb,rng=rng,tries=40)
        if v>63: C2[(o,i,'miss')]+=1; return None
        S=S2; C2[(o,i,'ok')]+=1
        if bump(S): return None
    return S
if __name__=='__main__':
    out=[]; nh=0
    while time.time()-t0<LIM:
        S=chain(); nh+=1
        if S is None: continue
        b=tail(S)
        if b is None: continue
        st=''.join(S.m.s); out.append((abs(b[0])*1500+abs(b[3]-.82)*200+200*sum(c not in 'FL' for c in st[:3]),b,st,[round(y) for y in S.m.y],S.ev,round(S.z.m,3),round(S.z.cp,3),list(S.log)))
    out.sort(key=lambda o:o[0]); pickle.dump(out[:30],open('full_%d.p'%seed,'wb')); print(seed,nh,len(out),sorted((str(k),v) for k,v in C2.items() if k[2]=='ok')); 
    for o in out[:3]: print(round(o[0],1),o[1],o[2:7])
