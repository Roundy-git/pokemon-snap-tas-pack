import pickle,glob
rA,rB=.1/65.9056625,.1/57.1852493; H=334
def times(q,c,tgt,rate,tmin,tmax,tol):
    """arrival time at tgt with n hovers in between; needs[] = what the picks must do"""
    d=((tgt-q)%1)/rate; res=[]
    for m in range(4):
        D=d+m/rate
        for n in range(0,6):
            t=D+n*H
            if not tmin-H<=t<=tmax: continue
            # first pick c is known; the rest are free in [60,660)
            if n==0: p=1. if c>D else 0
            else:
                if c>D: continue
                rem=D-c  # n-1 further hovers inside rem flying steps, then one long enough
                if n==1: p=max(0,min(1,(660-rem)/600))
                elif rem<60*(n-1): p=0
                else: p=max(0,min(1,(660*n-rem)/600)) and .5
            if p>0: res.append((t,n,p,D))
    return res
S=[]; seen=set()
for f in glob.glob('/srv/bz/bfw/seeds*.p'):
    for k,n,s,a,b,off,ln in pickle.load(open(f,'rb')):
        if 'A' not in a: continue
        key=(round(a['A'][0],3),a['A'][1]); 
        if key in seen: continue
        seen.add(key); S.append((k,a,b,off,ln))
print(len(S),'different rolls'); O=[]
for k,a,b,off,ln in S:
    qA,cA=a['A']; qB,cB=a['B']
    for tA,nA,pA,DA in times(qA,cA,.604,rA,1090,1900,0):
        if tA<1090: continue
        d0=((.505-qB)%1)/rB
        for m in range(4):
            D=d0+m/rB
            # B begins its hover exactly at .505 after nB earlier hovers
            for nB in range(0,4):
                T=D+nB*H
                if not T+10<=tA<=T+H-10: continue
                if nB==0: ok=abs(cB-D)<7; pick=0
                else:
                    rem=D-cB
                    if rem<60*nB or rem>660*nB: continue
                    ok=True; pick=rem
                if ok: O.append((round(tA),k,'A n%d p%.2f c%d'%(nA,pA,cA),'B n%d first c%d'%(nB,cB),'next B picks total %d'%pick,'qA %.3f qB %.3f'%(qA,qB),(b,off,ln),round(T)))
O.sort(); [print(o) for o in O[:22]]
