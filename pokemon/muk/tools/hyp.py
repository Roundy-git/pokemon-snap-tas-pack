from p5 import *
import collections
nm=sys.argv[1]; c=C3('hy'+nm,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(nm+'.p','rb'))); p=P5(c); t=time.time(); out=[]; pend=[]
hist=[]  # (T0,seed,a,pendflag)
p.turn(1)
while time.time()-t<48:
    T0=c.T(); s=c.e.w(SEED); n0=len(c.ev); a=1; pe=c.pend; D0=dict(zip(c.DP,p.dittos()[0])); seeds=[]
    o=c.e.step
    p.turn(a); 
    tt=[x for x in D0.values() if x<=T0+17]
    ev=[e for e in c.ev[n0:] if e[1] in(1,2,3) and e[2] in(0,1)]
    # only turns with one single G decision and no Ditto
    st={b:c.st[b] for b in (1,2,3)}
    new=[b for b in (1,2,3) if T0<c.st[b][2]<=T0+15]
    for q in list(pend):
        if c.T()-q[2]>25: 
            b=q[0]; s1=c.st[b]
            if s1[2]==q[2] or abs(s1[2]-q[2])<2:
                if s1[0]==1:
                    P=c.pose(b); best=min(range(3),key=lambda ch:(lambda v:math.hypot(v[0]-P[0],v[1]-P[1]))(c.w[b].walk((float(s1[3]),float(s1[4]),float(s1[5])),ch,c.T()-s1[2]+1)[1])); k=best
                else: k=-1
                out.append((b,q[2]-q[1],k,q[3],q[4]))
            pend.remove(q)
    if len(new)==1 and not tt: b=new[0]; pend.append((b,T0,c.st[b][2],s,pe))
print(len(out))
tab=collections.Counter()
for b,dt,k,s,pe in out:
    r=[]
    for m in range(0,72):
        x=adv(s,m); x,v=rr(x,200)
        if k<0:
            if v>=100: r.append((m,'i'))
        elif v>=100:
            for g in(0,4):
                y,w=rr(adv(x,g),300)
                if w%3==k: r.append((m,g))
    print(b,'dt',dt,'k',k,'pend',pe,'expected m',(4 if pe else 0)+4*max(0,dt-2),'consistent',[z for z in r if abs(z[0]-((4 if pe else 0)+4*max(0,dt-2)))<=9])
c.e.close()
