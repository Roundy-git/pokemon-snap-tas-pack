from p5 import *
c=C3('cal5',{}); c.pair=True; c.load(pickle.load(open('u2.p','rb'))); p=P5(c); L=[]
o=c.e.step
def st(b='',x=0,y=0,*a):
    s=c.e.w(SEED); T=c.T(); r=o(b,x,y,*a); L.append((c.T()-T0,draws(s,c.e.w(SEED)),'R' if 'R' in b.split() else '')); return r
c.e.step=st
for a in (1,0,1,0,7,0,7,1,1,3,0,1,0,5,0):
    T0=c.T(); L=[]; p.turn(a); print('a',a,'dT',c.T()-T0,'steps',len(L),' '.join('%d%s:%d'%(t,r,d) for t,d,r in L))
c.e.close()
