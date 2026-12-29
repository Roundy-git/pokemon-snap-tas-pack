import pickle,sys
f=lambda s:(s*0x343FD+0x269EC3)&0xffffffff
def adv(s,n):
    for _ in range(n): s=f(s)
    return s
def r(s,n): s=f(s); return s,(s>>16)*n>>16
C=pickle.load(open('/srv/me/nt0.p','rb')); C=[(T,n,int(s,16)) for T,n,s in C]
S0=[c for c in C if c[0]>=6800][0][2]
FIX=[(T,n) for T,n,_ in C if 6800<=T<=7352 and T!=7308]+[(7516,1),(7678,1),(7842,1),(8004,1)]
H0=7308; DUR=(130,70,162); GAP=46
SOL=[]
def spray(s,L,U,am,order):
    """calls from landing L (after species, anim, yaw) up to U; am: ambient [(T,n)]"""
    a=0.
    am=dict(am)
    for t in range(L+3,U+(1 if order else 0)):
        if t in am: s=adv(s,am[t])
        s,x=r(s,65536); a+=x/65536*.5
        if a>=1: a-=1; s=adv(s,3)
    return s
def target(s,L,U,am,junk,cyc):
    # landing at L of the real apple; fixed up at U
    s,a=r(s,100)
    if not 10<=a<20: return
    s,b=r(s,100)
    if b>=20: return
    s,y=r(s,360)
    for o in (0,1):
        q=spray(s,L,U,am,o); q,c=r(q,100); q,d=r(q,360); 
        if c>=50 and 180<=d<=235: SOL.append(dict(U=U,L=L,fy=d,my=y,o=o,junk=junk,cyc=cyc,c=c))
def rec(T,s,evs,last,junk,cyc):
    """T now; evs sorted future [(T,kind,n)]; last= last landing time"""
    if not evs: return
    E=evs[0]
    # option: insert landings before E
    t=max(T+1,last+GAP)
    nxU=[e for e in evs if e[1]=='U']
    if nxU:
        U=nxU[0][0]
        if 7600<=U<=7940 and E[1] in('U','A'):
            for L in range(U-54,U-46):
                if L>T and L<E[0]+0 and L>=last+GAP and (E[1]=='U' or E[0]>L): target(s,L,U,[(e[0],e[2]) for e in evs if e[1]=='A' and e[0]<=U],junk,cyc)
    if t<E[0]-1:
        q,a=r(s,100)
        if a>=30: rec(t,q,evs,t,junk+[(t,E[0])],cyc)
    # process E
    evs=evs[1:]; T=E[0]
    if E[1]=='A': rec2(T,adv(s,E[2]),evs,last,junk,cyc)
    elif E[1]=='H':
        s,a=r(s,180); U=T+60+a
        if U>7940: return
        rec2(T,s,sorted(evs+[(U,'U',2)]),last,junk,cyc)
    elif E[1]=='U':
        s,a=r(s,100); s,y=r(s,360); an=0 if a<20 else 1 if a<50 else 2
        if an==0: return # spray, skip
        rec2(T,s,sorted(evs+[(T+DUR[an],'H',1)]),last,junk,cyc+[(T,an,y)])
rec2=rec
rec(6805,adv(S0,2),sorted([(T,'A',n) for T,n in FIX if T>6800]+[(H0,'H',1)]),6790,[],[])
if __name__=='__main__':
    SOL.sort(key=lambda z:(len(z['junk']),z['U'])); print(len(SOL)); [print(x) for x in SOL[:40]]
    pickle.dump(SOL,open('dfs.p','wb'))
