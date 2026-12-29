from sh import *
import oracle
k=int(sys.argv[1]); nm=sys.argv[2]; V=eval(sys.argv[3])[k::3]; tag=sys.argv[4]; TZ=1484; e=open_('av%d'%k); t0=time.time(); R=[]
W0i={0x1e00034:0,0x1e02035:1,0x1e04036:2}
def view(P):
    f=struct.unpack('>6f',P[8:32]); E=np.array(f[:3]); d=np.array(f[3:])-E; d/=np.linalg.norm(d); return E,math.atan2(d[0],d[2]),math.asin(d[1])
def scene(P):
    w=[struct.unpack('>I5f',P[0x20+24*i:0x38+24*i]) for i in range(12)]; m=[(W0i[a[0]],a[1],a[2]+3000,a[3],a[4]-5000,a[5]) for a in w if a[0] in W0i]; m.sort(key=lambda a:-a[0]); return m
for off in V:
    if time.time()-t0>70: print('skip',off); continue
    aim=eval(sys.argv[5]) if len(sys.argv)>5 else (1.82,.555)
    for it in range(2):
        L,P,ks=shoot(e,nm,off,TZ,aim,1534); 
        E,y,p=view(P); m=scene(P); b=sv.opt(E+np.array([3000,0,-5000]),m,y=y,p=p,w=.08,n=5)
        cur=sv.ev(E+np.array([3000,0,-5000]),y,p,m)
        err=(y-aim[0],p-aim[1]); R.append((off,aim,L,P,round(cur[0]),b,(round(y,4),round(p,4)),cart(e)['p'])); aim=(b[1]-err[0],b[2]-err[1])
e.close()
for r,o in zip(R,oracle.prun([r[3] for r in R],n=1)):
    print(r[0],'real',o['score'],o['clr'][:4],o['tot'][:4],'| sim',r[4],'best',round(r[5][0]),[round(v,3) for v in r[5][1:3]],r[5][3],'view',r[6],[round(v) for v in scene(r[3])[0][2:5]],round(time.time()-t0),flush=True)
pickle.dump(R,open('au_%s%d.p'%(tag,k),'wb'))
