from ride import *
import importlib; O=pickle.load(open('/srv/lp/rec4.p','rb')); W='/srv/bz/w/'
def base(rec): v=struct.unpack('>6f',rec[8:32]); d=[v[3+i]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
C=[]
for s in sys.argv[1].split(','):
    for q in pickle.load(open('/srv/lp/evo2_%s.p'%s,'rb')):
        if q[2]>=3540 and all(abs(q[1][1]-c[1])+abs(q[1][2]-c[2])>.0003 or c[0]!=q[1][0] for c in C): C.append(q[1])
c0=C[0]; C=[(c0[0],c0[1]+i*.0003,c0[2]+j*.0002) for i in(0,-1,1,2,-2) for j in(0,1,-1)][1:]; Z=[]
lg,X=pickle.load(open('/srv/lp/ride2.p','rb')); r=Ride('r6',W+'p3.State',X=list(X)); e=r.e; Z=[]
def split(n):
    if n==0: return 0,0
    if abs(n)>=30: a=n//2; return a,n-a
    return (16 if n>0 else -16)+n,(-16 if n>0 else 16)
for c in C:
  k,dy,dp=c; y0,p0=base(O[k][3]); G=(y0+dy,p0+dp); T=(G[0]+.0053,G[1])
  for ps in range(1):
       e.load(W+'p3.State'); e.c={}; r.X=None; r.sx=r.sy=0; r.log=[]; done=0; L=O[k][0]
       while r.ls()<6690:
           if r.ls()<6460: r.step('Z')
           else: r.S=dict(eye=[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)],at=[e.rf(e.w(0x80382C30)+0x48+4*i) for i in range(3)]); r.step('Z',T,vmax=40,slew=2)
       def v(): r.S=dict(eye=[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)],at=[e.rf(e.w(0x80382C30)+0x48+4*i) for i in range(3)]); return r.B.view(r.S)
       for _ in range(6): r.sx=r.sy=0; r.step('Z')
       for t in range(6):
           cy,cp=v(); nx=round(-wrap(T[0]-cy)/KY); ny=round((T[1]-cp)/KP); a=split(nx); b=split(ny)
           if nx==0 and ny==0: break
           for i in (0,1): e.step('Z',a[i],b[i]); r.log.append(('Z',a[i],b[i])); r.idx()
           for _ in range(5): r.sx=r.sy=0; r.step('Z')
       cy,cp=v(); er=(wrap(T[0]-cy),T[1]-cp)
       while r.ls()<L: r.step('Z')
       for i in range(3): r.step('Z A')
       for i in range(6): r.step('Z')
       rec=e.rd(0x800B0598+0x3a0*2,0x3a0); f=base(rec); er=(wrap(G[0]-f[0]),G[1]-f[1]); T=(T[0]+er[0],T[1]+er[1]); Z.append((c,rec,list(r.log),list(r.X),er)); print(c[0],[round(x,5) for x in er],r.ls(),struct.unpack('>3f',rec[8:20])==struct.unpack('>3f',O[k][3][8:20]),flush=True)
       pickle.dump(Z,open('/srv/lp/fin6.p','wb'))
e.close()
