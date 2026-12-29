from p5 import *
c=C3('tt',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open('y3.p','rb'))); D=0x80382BFC; w=lambda a:c.e.w(a); T0=c.T(); p0=c.p(); print(T0,p0)
def cur(): return struct.unpack('>f',c.e.rd(0x80382CD0,4))[0]
import struct
S=c.save('a'); 
# earliest press that registers, greedy, 12 turns
n=0; tot=[]
for k in range(14):
    d=w(D); b='C_Right' if d==0 else 'C_Left'; S=c.save('b'); got=None
    for o in range(0,24):
        c.load(S)
        for i in range(o): c.step(raw=True)
        c.step(b,raw=True); c.step(b,raw=True); c.step(raw=True)
        if w(D)!=d: got=o; break
        c.step(raw=True)
        if w(D)!=d: got=o; break
    # finish: coast to the turn's 12th step
    S2=c.save('d'); 
    for i in range(9): c.step(raw=True)
    tot.append((got,c.T(),round(c.p(),4)))
print(tot); print('rate',(c.p()-p0)/(c.T()-T0))
c.e.close()
