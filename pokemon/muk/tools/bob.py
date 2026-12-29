from p4 import *
R=np.array(json.load(open('rail.json'))) if 'json' in globals() else None
import json; R=np.array(json.load(open('rail.json')))
c=C3('bob',{1:(930,-220,260)}); c.pair=True; c.load(pickle.load(open('u2.p','rb'))); p=P4(c); L=[]
for i in range(30):
    p.turn(0); E=view(c.e)[0]; q=c.p(); base=np.interp(q,R[:,0],R[:,2]); L.append((c.T(),round(E[1]-base,1),round(math.sin(2*math.pi*c.T()/240),2)))
for i in range(200):
    c.step(raw=True)
    if i%10==0: E=view(c.e)[0]; q=c.p(); L.append((c.T(),round(E[1]-np.interp(q,R[:,0],R[:,2]),1)))
print(L); c.e.close()
