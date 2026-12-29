from ph import *
import rs2
s=min(pickle.load(open('sn_Jd.p','rb')),key=lambda s:abs(s['k']-449)); U={q[0]:q for q in s['P']}
print({hex(k):(q[2],[round(v,2) for v in q[3:]]) for k,q in U.items()}); PT=rs2.PATH
idx=lambda i,x,z: int(np.argmin(np.hypot(PT[i][:,0]-x,PT[i][:,2]-z)))
print([idx(0,*[U[0x6030][j] for j in (3,5)]),idx(1,*[U[0x8d30][j] for j in (3,5)]),idx(2,*[U[0xba30][j] for j in (3,5)])],PT[2][286:293,:3].round().tolist(),PT[1][55:64,:3].round().tolist())
J=[]
import glob
F={}
for g in glob.glob('f1_*,*.p'): F.update(pickle.load(open(g,'rb')))
print([(t[0],round(t[3]),round(t[4]),round(t[5])) for t in F[0] if 225<=t[0]<275][::6])
for (i1,i2,i3) in eval(sys.argv[1]):
    for j in (18,22,26,30,34,38):
        t3=(449+j-421)/2; t1=(449+j-399)/2; F1=[t for t in F[0] if t[0]==225+j][0]; fx=F1[3:6]
        if 1:
            for pp in (1.755,1.77,1.785):
                q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pp)); q[1]=-1; E=rs2.eye(q); f=lambda i,k,t,o:(o,5,t,PT[i][k,0],PT[i][k,1],PT[i][k,2],PT[i][k,3])
                z=dict(k=0,p=pp,E=E,P=[(0x270,2,F1[2],*fx,F1[6]),f(0,i1,t1,0x6030),f(1,i2,t3,0x8d30),f(2,i3,t3,0xba30)]); c=math.atan2(PT[2][i3,0]-E[0],PT[2][i3,2]-E[2])
                for a in range(-1,6):
                    for pi in (.11,.14): J.append(((i1,i2,i3),449+j,round(fx[0]),pp,z,c-.12+.03*a,pi))
print(len(J)); O=prun([rec(z,y,p,0xba30) for *_,z,y,p in J],n=3); R={}
for (i,t,fx,pp,z,y,p),o in zip(J,O):
    k=(i,t,fx,pp)
    if o['score']>R.get(k,(0,))[0]: R[k]=(o['score'],round(y,3),p,o['same'],o['clr'][:4],o['tot'][:4])
seen={}
for k in sorted(R,key=lambda k:-R[k][0]):
    seen[k[0]]=seen.get(k[0],0)+1
    if seen[k[0]]<=3: print(k,R[k])
