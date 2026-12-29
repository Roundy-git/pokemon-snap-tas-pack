# quick cart spots: gentle look to the side before zooming; mt/cp at the photo are predicted from the locked speed. args tag k secs
import random; from fin1 import *
tag,k,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); random.seed(k*7+int(time.time())); st='/srv/bz/w/%s_end.State'%tag
B_=[(1126,1176,(1189,1211)),(1126,1175,(1188,1210)),(1125,1176,(1190,1213)),(1126,1176,(1188,1210)),(1125,1175,(1187,1210)),(1125,1177,(1189,1210)),(1126,1174,(1188,1210)),(1125,1176,(1188,1211)),(1126,1177,(1188,1209))]
e=Gm('g%d'%k,secs=secs+40); t0=time.time(); O=[]; mine=[b for i,b in enumerate(B_) if i%3==k%3]; random.shuffle(mine); mine=mine[:2]
for b in mine:
    r0,c2,off=b; e.load(st); e.c={}; e.f=1124; e.log=[]
    while e.f<1224:
        f=e.f; v=0x1000 if f>=r0 and f!=1165 and not off[0]<=f<off[1] else 0
        if 1158<=f<1161 or c2<=f<c2+3: v|=0x100
        e.frame(v)
    s2='/srv/bz/w/h%s_%d_%d_%d.State'%(tag,r0,c2,off[1]); e.save(s2); pre=list(e.log); tt=time.time()
    while time.time()-tt<(secs-22)/len(mine):
        z=random.randint(1243,1252); n=random.randint(4,18); n0=random.randint(1225,max(1226,z-n)); x=random.choice([-1,1,1])*random.randint(25,55); e.load(s2); e.c={}; e.f=1224; e.log=[]; sm=Smooth(55,9); A=[]
        while e.f<z+10:
            f=e.f; v=0x1000|(0x20 if f>=z else 0)
            if n0<=f<n0+n: v|=(x&255)<<16
            if f>=z+3: A.append((f,e.mt(),e.rf(M+4)))
            if f==z+2: yw=Bot(e).view(snap(e))[0]
            e.frame(sm(v))
        bs=float(np.median(np.diff([a[1] for a in A[:]]))) ; bb=(A[-1][1]-A[0][1])/(A[-1][0]-A[0][0])
        O.append((b,z,n0,n,x,A,s2,pre,list(e.log),yw))
    pickle.dump(O,open('/srv/bz/spots_%s_%d_%d.p'%(tag,k,int(t0)),'wb'))
print(k,len(O)); e.close()
