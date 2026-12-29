from ph import *
import rs2
s=min(pickle.load(open('sn_Jd.p','rb')),key=lambda s:abs(s['k']-449)); U={q[0]:q for q in s['P']}
print({hex(k):(q[2],[round(v,2) for v in q[3:]]) for k,q in U.items()}); PT=rs2.PATH
idx=lambda i,x,z: int(np.argmin(np.hypot(PT[i][:,0]-x,PT[i][:,2]-z)))
print([idx(0,*[U[0x6030][j] for j in (3,5)]),idx(1,*[U[0x8d30][j] for j in (3,5)]),idx(2,*[U[0xba30][j] for j in (3,5)])],PT[2][286:293,:3].round().tolist(),PT[1][55:64,:3].round().tolist())
J=[]
for (i1,i2,i3) in eval(sys.argv[1]):
    for t3 in (12.,):
        t1=t3+(i3-i1)/2
        for fx in ((2041,-11,108),(2090,-9,60),(2090,-14,110),(2140,-15,60),(2140,-22,110),(2190,-21,60),(2240,-26,60),(2190,-30,110)):
            for pp in (1.76,1.775):
                q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pp)); q[1]=-1; E=rs2.eye(q); f=lambda i,k,t,o:(o,5,t,PT[i][k,0],PT[i][k,1],PT[i][k,2],PT[i][k,3])
                z=dict(k=0,p=pp,E=E,P=[(0x270,4,40.,*fx,2.4),f(0,i1,t1,0x6030),f(1,i2,t3,0x8d30),f(2,i3,t3,0xba30)]); c=math.atan2(PT[2][i3,0]-E[0],PT[2][i3,2]-E[2])
                for a in range(-1,6): J.append(((i1,i2,i3),t3,fx[0]+fx[2]/1000,pp,z,c-.12+.03*a,.125))
print(len(J)); O=prun([rec(z,y,p,0xba30) for *_,z,y,p in J],n=3); R={}
for (i,t,fx,pp,z,y,p),o in zip(J,O):
    k=(i,t,fx,pp)
    if o['score']>R.get(k,(0,))[0]: R[k]=(o['score'],round(y,3),o['same'],o['clr'][:4],o['tot'][:4])
seen={}
for k in sorted(R,key=lambda k:-R[k][0]):
    seen[k[0]]=seen.get(k[0],0)+1
    if seen[k[0]]<=9: print(k,R[k])
