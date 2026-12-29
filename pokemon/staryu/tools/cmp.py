from live import *
g=pickle.load(open('Gz1.p','rb'))[0]; X_=pickle.load(open('X_a.p','rb')); I=X_['I']
e=Biz('cmp',secs=60); e.step(); e.load('/srv/bz/w/P3z1.State'); 
for b,x,y in I[:3]: e.step(b,x,y)
c=getC(e); D=pickle.load(open('D_P3z1.p','rb')); import final1; c2=final1.load(D); print(c.m,c2.m,c.ms,c2.ms,list(c.t)==list(c2.t)); sm=D['sm']; pd=sm; n=0
for i,(b,x,y) in enumerate(I[3:3+385]):
    X.cstep(ct.byref(c2),sm,.5); sm=pd; pd=D['sR'] if 'R' in b.split() else D['sm']
    e.step(b,x,y); m=e.rf(M); bl=e.w(e.w(M+8))
    if m!=c2.m and n<12: print(i,b,bl,m,c2.blk,c2.m,e.w(0x80040CF4),round(e.rf(0x802D2828),3)); n+=1
e.close()
