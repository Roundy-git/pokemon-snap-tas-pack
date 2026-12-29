from p5 import *
c=C3('tq',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open('y3.p','rb'))); p=P5(c); n0=len(c.inp)
for a in (0,0,0,0): tight_turn(p,a)
I=[(b if type(b) is str else b[0]) for b in c.inp[n0:]]; c.load(pickle.load(open('y3.p','rb'))); q=c.p(); L=[]
for i,b in enumerate(I):
    t=c.T(); c.step(b,raw=True); v=c.p(); L.append('%s%d:%d,%.1f,%.2f'%(b[2:3],c.T()-20932,c.e.w(0x80382BFC),(v-q)*1e4,c.e.rf(0x80382CD0))); q=v
print(' '.join(L)); c.e.close()
