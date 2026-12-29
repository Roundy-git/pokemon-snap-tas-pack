from ph import *
import rs2
s=min(pickle.load(open('sn_Jd.p','rb')),key=lambda s:abs(s['k']-449)); U={q[0]:q for q in s['P']}
print({hex(k):(q[2],[round(v,2) for v in q[3:]]) for k,q in U.items()}); PT=rs2.PATH
idx=lambda i,x,z: int(np.argmin(np.hypot(PT[i][:,0]-x,PT[i][:,2]-z)))
print([idx(0,*[U[0x6030][j] for j in (3,5)]),idx(1,*[U[0x8d30][j] for j in (3,5)]),idx(2,*[U[0xba30][j] for j in (3,5)])],PT[2][286:293,:3].round().tolist(),PT[1][55:64,:3].round().tolist())
J=[]
for (i2,an,c2) in eval(sys.argv[1]):
    for k in eval(sys.argv[2]):
        if an!=5 or 1:
            t2=(k-c2)/2
            if not 0<=t2<=64: continue
            i1,i3=269,290; t3=(k-421)/2; t1=(k-399)/2
            for pp in (1.765,1.78):
                q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pp)); q[1]=-1; E=rs2.eye(q); f=lambda i,k_,t,o,an=5:(o,an,t,PT[i][k_,0],PT[i][k_,1],PT[i][k_,2],PT[i][k_,3])
                z=dict(k=0,p=pp,E=E,P=[(0x270,4,40.,2216,-25,80,2.4),f(0,i1,t1,0x6030),f(1,i2,t2,0x8d30,an),f(2,i3,t3,0xba30)]); c=math.atan2(PT[2][i3,0]-E[0],PT[2][i3,2]-E[2])
                for a in range(-1,5):
                    for pi in (.115,.135): J.append(((i2,an,c2,k),pp,z,c-.12+.035*a,pi))
print(len(J)); O=prun([rec(z,y,p,0xba30) for *_,z,y,p in J],n=3); R={}
for (i,pp,z,y,p),o in zip(J,O):
    k=(i,pp)
    if o['score']>R.get(k,(0,))[0]: R[k]=(o['score'],round(y,3),o['same'],o['clr'][:4],o['tot'][:4])
seen={}
for k in sorted(R,key=lambda k:-R[k][0]):
    seen[k[0]]=seen.get(k[0],0)+1
    if seen[k[0]]<=1: print(k,R[k])
