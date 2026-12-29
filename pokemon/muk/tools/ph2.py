from p5 import *
import collections
c=C3('ph2',{}); c.pair=True; c.load(pickle.load(open('u2.p','rb'))); p=P5(c); e=c.e; o=e.step; L=[]
import struct
def ob():
    r=[]
    for q in pokes(e,(88,41,109,39,70,71)):
        if q['id']==88 and q['beh']!=4: continue
        rate,Ln={88:(.5,36),41:(2,64),109:(.5,50),39:(.5,50)}.get(q['id'],(0,1))
        if rate: r.append(round(((q['at']/rate-T())%(Ln/rate)),1))
    return r
def T(): return e.w(0x80040CF4)
def st(b='',x=0,y=0,*a):
    s=e.w(SEED); t=T(); r=o(b,x,y,*a); L.append((T()-t,e.w(0x80040CF8),e.w(0x800497F0) if 0 else 0,ob(),draws(s,e.w(SEED)),b)); return r
c.e.step=st
for a in (0,1,0,1,0): p.turn(a)
for l in L: print(*l)
e.close()
