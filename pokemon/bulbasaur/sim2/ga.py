# ga.py seed secs states : plans that bring all three together early
from sr import *
sd,sec=int(sys.argv[1]),float(sys.argv[2]); S=sys.argv[3].split(); os.makedirs('gat',exist_ok=True); C.c_int.in_dll(AL,'PBALL').value=[10,30,20,35][sd%4]; t0=time.time(); k=sd*1000; rg=random.Random(sd); W={n:wb(open('st/w_%s.wb'%n,'rb').read()) for n in S}
while time.time()-t0<sec:
    k+=1; n=rg.choice(S); W[n].nrand=0; L=sorted((anneal(W[n],None,rg.randint(4,9),0,1.5,k*10+i,300,mode=2) for i in range(4)),key=lambda r:-r[0]); r=anneal(W[n],L[0][1],3,L[0][2],4,k+7,120,mode=2); r=anneal(W[n],r[1],3,r[2],3,k+8,30,mode=2); L,z=steps(W[n],r[1],r[2],r[3]); D=max(math.hypot(z.v[i].x-z.v[(i+1)%3].x,z.v[i].z-z.v[(i+1)%3].z) for i in range(3))
    print(round(r[0]),n,k,'steps',len(L),'dist',round(D),'m%.3f'%(z.c.blk+z.c.m),'nr',z.nrand,[SN[v.st] for v in z.v],[round(math.hypot(v.x-z.c.eye[0],v.z-z.c.eye[2])) for v in z.v],''.join('B' if a[4]==0x4000 else 'a' for a in r[1]),flush=True); pickle.dump((n,r),open('gat/%05d_%s_%d.p'%(-r[0],n,k),'wb'))
