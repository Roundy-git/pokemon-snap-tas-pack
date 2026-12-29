# balls 2 and 3 : args src tag seed lim
from p5 import *; import random
src,tag,seed,lim,B=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); t=time.time(); random.seed(seed)
W_=lambda a:(a+math.pi)%(2*math.pi)-math.pi
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=False; c.load(pickle.load(open(src+'.p','rb'))); h1=[e[0] for e in c.ev if e[1]==B and e[2]==3][-1]; p=P5(c,W=50,H=6); S0=c.save('ro0'); nt=0; k0=len([e for e in c.ev if e[1]==B and e[2]==3])
def tn(b,R=0):
    T0=c.T()
    while c.T()<T0+16: c.step((b if c.T()<T0+2 else '')+(' R' if c.T()<T0+R else ''),raw=True)
while time.time()-t<lim:
    c.load(S0); nt+=1; hs=[h1]; ok=True; pp=[]; mode=random.choice(('LR','RL','wait','stay'))
    for k in range(k0,3):
        while c.T()<hs[-1]+2: c.step(raw=True)
        if mode in('LR','RL'):
            for b in mode: tn({'L':'C_Left','R':'C_Right'}[b],random.choice((0,0,4,16)))
        elif mode=='wait':
            for i in range(random.randint(10,30)): c.step(raw=True)
        n0=len(c.ev); r=shoot(c,p,B,verbose=0,tmin=hs[-1]+47,maxn=60) if c.st[B][0]!=1 else False
        if not r: ok=False; pp.append('nothrow%d T%d p%.3f %s'%(k,c.T(),c.p(),c.st[B][0])); break
        while c.T()<r+3: c.step(raw=True)
        h=[e for e in c.ev[n0:] if e[1]==B and e[2]==3]; pp.append((k,r,h[-1][0] if h else None,round(c.p(),4)))
        if not h: ok=False; break
        hs.append(h[-1][0])
    q=c.pose(B); print(nt,mode,'OK' if ok else 'no',pp,[round(v,2) for v in q],info(c)[:120] if ok else '','%.0fs'%(time.time()-t),flush=True)
    if ok: pickle.dump(c.save('n%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
c.e.close()
