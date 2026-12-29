import pickle,glob,sys,itertools
from fs import *
AMB=(3058,3220)
def enum(seed,T0,vis,t,loghist,js):
    """from T0 (2952): seed current. fixed state known. js sorted junk landing ticks. returns fixed emergences list & seed timeline"""
    pass
def sim(log,js,L):
    """analytic: events in tick order up to L. returns None if junk spawns; else (seed at L, next emergence TE)"""
    a=log[-1]; s=a[1]; T=a[0]; ev=[]
    # fixed state
    vis=not a[3]&3
    if vis:
        em=max(b[0] for b,c in zip(log[1:],log) if c[3]&3 and not b[3]&3) if any(c[3]&3 and not b[3]&3 for b,c in zip(log[1:],log)) else None
        if em is None: return None
        sb=[c[1] for b,c in zip(log[1:],log) if b[0]==em][0]; an=rolls(sb,1)[0][0]*100>>16
        d=130 if an<20 else 70 if an<50 else 162; fx=('end',em+d)
        if an<20: return None
    else:
        en=[(b[0],c[1]) for b,c in zip(log[1:],log) if not c[3]&3 and b[3]&3]
        if not en: return None
        w=rolls(en[-1][1],1)[0][0]*180>>16; fx=('em',en[-1][0]+60+w)
    if fx[1]<=T: return None
    amb=list(AMB); js=list(js)
    while True:
        c=[(fx[1],0)]+([(amb[0],1)] if amb else [])+([(js[0],2)] if js else [])
        t,k=min(c)
        if t>=L: break
        if k==1: s=s1(s); amb.pop(0)
        elif k==2:
            r,s=rolls(s,1); js.pop(0)
            if r[0]*100>>16<30: return None
        else:
            if fx[0]=='end': r,s=rolls(s,1); fx=('em',t+60+(r[0]*180>>16))
            else:
                r,s=rolls(s,2); an=r[0]*100>>16
                if an<20: return None
                fx=('end',t+(70 if an<50 else 162))
    return s,fx
if __name__=='__main__':
    D=[x for f in glob.glob('j[23]_*.p') for x in pickle.load(open(f,'rb'))]; sd={x[1][-1][1] for x in D}; print(len(D),len(sd)); H=[]; seen=set()
    for pl,log in D:
        if log[-1][1] in seen: continue
        seen.add(log[-1][1])
        for m in range(0,4):
            for js in itertools.combinations(range(2990,3140,10),m):
                if any(b-a<50 for a,b in zip(js,js[1:])): continue
                for L in range(max(3080,js[-1]+50 if js else 0),3186,4):
                    q=sim(log,js,L)
                    if not q: continue
                    s,fx=q; r,_=rolls(s,3)
                    if fx[0]=='em' and 42<=fx[1]-L<=54 and 10<=r[0]*100>>16<20 and r[1]*100>>16<20: H.append((log[-1][1],m,js,L,fx[1],r[2]*360>>16,pl))
    u={}
    for h in H: u.setdefault((h[0],h[1],h[5],h[4]),[]).append(h)
    for k,v in sorted(u.items(),key=lambda z:z[0][1]): print(k,len(v),v[len(v)//2][2:])
    pickle.dump(u,open('cand.p','wb'))
