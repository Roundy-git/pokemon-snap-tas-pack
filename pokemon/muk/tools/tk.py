from p5 import *
c=C3('tk',{}); c.pair=True; c.load(pickle.load(open('u2.p','rb'))); p=P5(c); e=c.e; o=e.step; L=[]
def at(): return [q['at'] for q in pokes(e) if q['beh'] in(1,2,3)]+[q['at'] for q in pokes(e,(41,)) if q['beh']==1]
pr=[c.T(),at(),e.w(SEED)]
def st(b='',x=0,y=0,*a):
    r=o(b,x,y,*a); T=c.T(); A=at(); d=[round(v-w,2) for v,w in zip(A,pr[1])]; dr=draws(pr[2],e.w(SEED)); L.append((T-pr[0],d,dr)); pr[:]=[T,A,e.w(SEED)]; return r
c.e.step=st
for a in (0,1,0,1,7,0): p.turn(a)
i=0; tot=0
for dT,d,dr in L: print(dT,d,dr,end=' | '); 
