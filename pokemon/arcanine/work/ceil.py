# free placement polish around the best simulated photos: how much higher could the same picture go
from ann import *
import judge as J
import glob
if __name__=='__main__':
    F=sorted(glob.glob('pool2/*.p'),reverse=True)[:40:10]; ST=[]
    for f in F:
        r=pickle.load(open(f,'rb')); n=os.path.basename(f).split('_')[1]; _,z=J.steps(J.ld(n),r[1],r[2]); b=r[3]; e=np.array(z.c.eye); v=sorted(range(3),key=lambda i:i!=b[3]); i=int(np.argmin(np.linalg.norm(E[:,:3]-e,axis=1)))
        m=[]
        for k in v:
            q=z.v[k]; an=int(q.an); m.append([an,min(TOP[an],int(round(q.at/STEP[an]))*STEP[an]),q.x,q.y,q.z,q.yaw])
        ST.append(dict(eye=E[i,:3],i=i,m=m,yaw=b[1],pitch=b[2])); s,mt=build(ST[-1]); print(os.path.basename(f),'start',round(cs(fast(s,ST[-1]['eye'],at_of(ST[-1]['eye'],b[1],b[2]),mt))),[math.dist((a[2],a[4]),(c[2],c[4])) for a,c in ((m[0],m[1]),(m[0],m[2]),(m[1],m[2]))])
    with Pool(4) as p: R=p.starmap(run,[((k,float(sys.argv[1]),[0,1,2,3,5,6],(-2300,700),float(sys.argv[2])),ST[k%len(ST)]) for k in range(4)])
    R=sorted([x for r in R for x in r],key=lambda x:-x[0])
    for f,S in R: print(*desc(f,S),round(S['pitch'],2))
