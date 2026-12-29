# steer G2 along the listed walks until it stands where the last short walk ends well. args src tag seed lim minF
from p5 import *; from f2n import F2N; import random
src,tag,seed,lim,cand,minf=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5],float(sys.argv[6]); t=time.time(); random.seed(seed); W_=lambda a:(a+math.pi)%(2*math.pi)-math.pi
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open(src+'.p','rb'))); c.pair=True; p=P5(c,W=50,H=6); g=c.gw(2); T0=c.T(); td,v=p.cur(2); v0=tuple(map(float,v)); t0=td-T0
G=[a for a in pickle.load(open(cand+'.p','rb')) if a[1]+6*a[2]>=minf]; ND={}   # decision pose -> best remaining time
for a in G:
    q=v0; tt=t0; path=a[4]; st=[(q,tt)]
    for ch in path[:-1]: n,e=g.walk(q,ch); q=tuple(map(float,e)); tt+=n+(0 if n>=144 else 72); st.append((q,tt))
    for i,(q,tt) in enumerate(st):
        k=tuple(round(x,2) for x in q); rem=a[0]-tt; last=(i==len(st)-1)
        if k not in ND or rem<ND[k][0]: ND[k]=(rem,ND.get(k,(0,0))[1] or last)
        elif last: ND[k]=(ND[k][0],True)
KP=list(ND); print('nodes',len(KP),'last',sum(ND[k][1] for k in KP),flush=True); KA=np.array(KP)
def match(q):
    d=np.hypot(KA[:,0]-q[0],KA[:,1]-q[1])+60*np.abs((KA[:,2]-q[2]+math.pi)%(2*math.pi)-math.pi); i=int(d.argmin()); return (KP[i],float(d[i]))
def ok():
    if 1 in c.st and c.st[1][0]<2:
        e=p.cur(1)[1]
        if F1(e[0],e[1])<-30: return None
    if c.st[2][0]>=2: return None
    td,v=p.cur(2); k,d=match(v); return (td,k,d) if d<16 else None
st=[[c.save('r0'),0,[]]]; c.pend=0; n=nb=0; top=0; out=0; b0=None
O=[0,1,0,1,2,3,4,5]
while time.time()-t<lim and st:
    s=st[-1]
    if len(s[2])>=6: st.pop(); nb+=1; continue
    c.load(s[0]); c.pend=s[1]; u=[a for a in (0,1) if a not in s[2]]; hot=c.p()>.75+(c.T()-T0)*.00006; a=random.choice(u) if u and (hot or random.random()<.7) else random.choice([a for a in (0,1,2,3,4,5) if a not in s[2]]); s[2].append(a); tight_turn(p,a); n+=1; q=c.pend; r=ok()
    if not r: continue
    if c.p()>.9: st=st[:max(1,len(st)//2)]; continue
    td,k,d=r; st.append([c.save('r%d'%(len(st)%60)),q,[]]) if len(st)<59 else st.append([c.save('r%d'%len(st)),q,[]])
    if c.T()>top+60: top=c.T(); print(c.T(),'p%.4f'%c.p(),'rem',ND[k],'d%.0f'%d,'turns',n,'back',nb,info(c)[16:],'%.0fs'%(time.time()-t),flush=True)
    if ND[k][1] and 66<=td-c.T()<=100 and c.e.w(0x80382BFC)==0:
        out+=1; pickle.dump(c.save('o%d'%out),open('%s_%d.p'%(tag,out),'wb')); print('READY',out,td-c.T(),k,'d%.0f'%d,info(c),'%.0fs'%(time.time()-t),flush=True); st=st[:max(1,len(st)-random.randint(3,14))]
        if out>=5: break
print('end',n,nb,len(st)); c.e.close()
