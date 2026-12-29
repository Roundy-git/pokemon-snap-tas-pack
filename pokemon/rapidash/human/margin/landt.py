from ph import *
# replay a noisy run's own inputs, re-aim only after the last apple, and take real photos
f,n,tag,kA=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); r=pickle.load(open('hm_%s.p'%f,'rb'))[1][n]; inp=r['inp']; ks=[i for i,v in enumerate(inp) if v[0]=='A'][-1]+1
d=D('ld'+tag,'S0',secs=112)
for b,x,y in inp[:ks]: d.step(b,x,y)
d.sx=d.sy=0; d.save('LD'+tag); R=[];H=[];V=[]
def recaim(b): E=struct.unpack('>6f',b[8:32]); return math.atan2(E[3]-E[0],E[5]-E[2]),math.asin((E[4]-E[1])/20)
T=time.time()
for ya,pa,kA in eval(sys.argv[5]):
    d.load('LD'+tag); d.sx=d.sy=0
    while d.k<298: d.steer(ya,pa,'',mx=75,sl=12,gain=420)
    while d.k<kA: d.step('Z',0,0)
    d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    b=bytes(d.e.rd(0x800B0598,0x3a0)); R.append(b); H.append(list(d.inp)); V.append((ya,kA)+recaim(b))
    if time.time()-T>62: break
pickle.dump((V,R,H),open('land_%s.p'%tag,'wb')); d.e.close(); print('last apple',ks)
for v,o in zip(V,prun(R,n=1)): print(o['score'],np.round(v,4),o['same'],o['clr'][:3])
