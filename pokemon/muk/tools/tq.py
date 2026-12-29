from p5 import *
c=C3('tq',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open('y3.p','rb'))); p=P5(c); T0,p0=c.T(),c.p()
for a in (0,0,0,0,0,1,1,1,1,1,0,1,0,1): 
    t,q=c.T(),c.p(); ok=tight_turn(p,a); print(a,ok,c.T()-t,round((c.p()-q)*1e4,1),end=' | ')
print('rate',(c.p()-p0)/(c.T()-T0)); c.e.close()
