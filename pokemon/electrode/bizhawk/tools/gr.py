import sys; sys.path.insert(0,'/tmp/w'); from base0 import *; import math
B={}
for t in ('q1','q2','q3'):
    for o in pickle.load(open('/tmp/w/bz/%s.p'%t,'rb')): B[o['p']['L']]=o['ph'][-1]
eye={l:struct.unpack('>3f',p[8:20]) for l,p in B.items()}
J=[];K=[]
def mk(p,E,y,pi):
    A=(E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y)); q=bytearray(p); q[8:20]=struct.pack('>3f',*E); q[20:32]=struct.pack('>3f',*A); return bytes(q)
for fr in (0,.33,.67,1):
    E=[a+(b-a)*fr for a,b in zip(eye[835],eye[836])]
    for y in [-1.4615+.0005*i for i in range(10)]:
        for pi in [-.042+.003*i for i in range(9)]: J.append(mk(B[836],E,y,pi)); K.append((round(E[0],1),round(y,4),round(pi,3)))
R=prun(J); 
for ex in sorted({k[0] for k in K}):
    print(ex)
    for y in sorted({k[1] for k in K}): print(y,[R[i]['score'] for i,k in enumerate(K) if k[0]==ex and k[1]==y])
