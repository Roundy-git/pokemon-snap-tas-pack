from cs import *
LG=pickle.load(open('sl.p','rb')); c=None; bad=0; n=0; pT=None; out=[]
for i,q in enumerate(LG):
    M=[f(x) for x in q['M'][:12]]
    if c is None: # start: replay a single anim from block start
        c=newblk(3,1.0,0); c.ms=M[0]; c.m=1.0
        X.cstep(c,M[10],M[1]); print('start',c.m,M[0],c.ms,M[9],c.at,f(q['at'])); c.at=f(q['at']); c.m=M[0]; c.ms=M[9]; at=c.at
        for z in(0,1): c.tl[z]-=at
        for z in range(4): c.t[z]=at
        continue
    if q['T']==pT and M[0]==c.m: continue
    X.cstep(c,f(LG[i-1]['M'][10]),M[1]); pT=q['T']; n+=1
    k=q['k']; t0=f(k[0,4][1][1]); t1=f(k[1,4][1][1])
    ok=(c.m==M[0],c.ms==M[9],c.at==f(q['at']),c.t[0]==t0,c.t[2]==t1)
    if not all(ok):
        bad+=1
        if bad<40: print(i,q['T'],q['blk'],c.blk,ok,c.m,M[0],c.ms,M[9],c.at,f(q['at']),c.t[0],t0,c.t[2],t1)
        c.m=M[0]; c.ms=M[9]; c.at=f(q['at']); c.t[0]=t0; c.t[2]=t1; c.t[1]=f(k[0,8][1][1]); c.t[3]=f(k[1,8][1][1])
print(n,bad)
