from jp import *
import pickle
I=pickle.load(open('st/h6n0.p','rb'))[0]; I0=pickle.load(open('st/k3.p','rb'))[0]; assert I[:len(I0)]==I0
a=max(i for i,u in enumerate(I) if 'A' in u[0]); print('throw input',a,len(I0),len(I))
g=JG('t5',112); g.load('k3'); 
for u in I[len(I0):a+2]: g.step(*u)
print('T',g.T(),'p',g.z.m,'di',g.z.di); g.save('h6w')
E=int(sys.argv[1]); 
def cross(z,nor):
    """tick at which block 3 starts: C_Up then R held except nor steps in the middle"""
    q=cpy(z); k=0
    while q.blk==2 and k<900: co.step(q,8 if k==0 else (0 if 40<=k<40+nor else 0x10),0,0); k+=1
    return q.t+1
print('fastest',cross(g.z,0)); nor=0
while cross(g.z,nor)<E and nor<300: nor+=1
print('nor',nor,cross(g.z,nor)); z0=g.z.t; k=0
while g.z.blk==2 or g.z.blk==3 and False:
    s=g.z.t-z0; g.step('C_Up' if s==0 else ('' if 40<=s<40+nor else 'R')); 
print('entered T',g.T(),g.z.t,'err',g.err,'lag',g.lag[-5:]); M=g.jm(); [print(m) for m in M if m[0]==39]; g.save('b6'); g.e.close()
