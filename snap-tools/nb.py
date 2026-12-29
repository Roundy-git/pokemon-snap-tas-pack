from s1 import *; import random; random.seed(int(sys.argv[1]))
r=pickle.load(open('/mnt/project-files/pokemon/meowth/run4520/run.p','rb')); p=r['ph'][0]; E0=struct.unpack('>3f',p[8:20]); at0=struct.unpack('>3f',p[20:32]); X,Y,Z=getpk(p,1)[1:4]; T=(X,Y+66,Z)
# pixel of T in original
d=[at0[i]-E0[i] for i in range(3)]; yaw=math.atan2(d[0],d[2]); pit=math.asin(d[1]/math.sqrt(sum(v*v for v in d)))
import itertools
def err(q): a,_=aim_px(E0,T,*q); return sum((a[i]-at0[i])**2 for i in range(3))
q=[34.6,16.]; st=1.
while st>1e-4:
    b=min(((err([q[0]+dx*st,q[1]+dy*st]),q[0]+dx*st,q[1]+dy*st) for dx in(-1,0,1) for dy in(-1,0,1))); 
    if [b[1],b[2]]==q: st/=2
    q=[b[1],b[2]]
print('px of 4520',q,err(q)); ph=[p];K=[('base',)]
def add(tag,a,b,E=E0,b0=None,t=None):
    at,_=aim_px(E,T,a,b); s=setf(p,8,*E,*at)
    if b0 is not None: s=setpk(s,1,t=b0)
    if t is not None: s=setpk(s,2,t=t)
    ph.append(s); K.append(tag)
for sg in(.05,.15,.3,.6,1.2):
    for _ in range(260): add(('aim',sg),q[0]+random.gauss(0,sg),q[1]+random.gauss(0,sg))
for db in(-4,-2,2,4):
    for _ in range(130): add(('beat',db),q[0]+random.gauss(0,.3),q[1]+random.gauss(0,.3),b0=44+db)
for dt in(1.28,2.56,-1.28):
    for _ in range(130): add(('idle',dt),q[0]+random.gauss(0,.3),q[1]+random.gauss(0,.3),t=1.92+dt)
for dx in(-4,4):
    o=eye_at(E0[0]); e2=eye_at(E0[0]+dx); E=[E0[i]+e2[i]-o[i] for i in range(3)]
    for _ in range(130): add(('cart',dx),q[0]+random.gauss(0,.3),q[1]+random.gauss(0,.3),E=E)
r=prun(ph); D={}
for k,a in zip(K,r): D.setdefault(k,[]).append(a['score'])
for k,v in D.items(): print(k,len(v),'med',sorted(v)[len(v)//2],{t:'%.1f%%'%(100*sum(x>=t for x in v)/len(v)) for t in(4450,4470,4490,4500,4510,4520)})
