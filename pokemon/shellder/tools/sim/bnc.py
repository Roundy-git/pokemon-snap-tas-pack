# bounce search: throw step t0 (relative to photo), aim (yaw,pitch) ; ride from recorded log
import pickle,numpy as np,math,sys
PP=pickle.load(open('/tmp/sh/s/paths.p','rb')); OFF=np.array([0,25.,0]); RAD=50.6
def cen(i,k): return PP[i][min(max(k,0),len(PP[i])-1)]+OFF
def fly(E0,cv,y,p,ks,n=75):
    """E0 eye at press, cv cart velocity, ks = k of S1..S3 at press step ; returns hits [(step,i)]"""
    v=50*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)])+cv; x=np.array(E0,'f8'); H=[]
    for s in range(1,n):
        h=v*.5; sp=np.linalg.norm(h); u=h/sp; best=None
        for i in range(3):
            k=ks[i]+s
            if k<1 or k>=len(PP[i])-2: continue
            c=cen(i,k); d=c-x; D=np.linalg.norm(d); f=u@d
            if f>0 and RAD**2>=D*D-f*f:
                t=f-math.sqrt(RAD**2-(D*D-f*f))
                if t<sp and (best is None or t<best[0]): best=(t,i,c)
        if best:
            t,i,c=best; hp=x+t*u; nn=c-hp; nn/=np.linalg.norm(nn); r=u-2*(u@nn)*nn; v=r*sp*.5; v[1]-=.6
            if np.linalg.norm(v)<10: v=nn*10
            x=hp+v*.5; H.append((s,i))
        else: v[1]-=.6; x=x+v*.5
        if x[1]<-20: break
    return H,x
def ride_rows(f,j):
    R=pickle.load(open(f,'rb'))[j]; lg=R[1]; P={}
    for w in lg: P[w[0]]=w   # step -> last sample
    return R,P
if __name__=='__main__':
    f,j=sys.argv[1],int(sys.argv[2]); R,P=ride_rows(f,j); ev=R[4]; k1=R[2][6]['k'][0]; print(R[0],R[2][6]['k'])
    N=sorted(P); t0T=[n for n in N if P[n][6]==0][0] # step of S1 launch
    phn=t0T+142; d={i:R[2][6]['k'][i]-R[2][6]['k'][0] for i in range(3)}
    out={}
    for dt in range(-75,-56):
        n=phn+dt; m=min(N,key=lambda a:abs(a-n)); E=np.array(P[m][5]); m2=min(N,key=lambda a:abs(a-n-6)); cv=(np.array(P[m2][5])-E)/max(1,m2-m)
        ks=[142+d[i]+dt for i in range(3)]; c=cen(2,ks[2]+22)
        by=math.atan2(c[0]-E[0],c[2]-E[2])
        for dy in np.arange(-.3,.3,.012):
            for p in np.arange(.2,1.0,.012):
                H,x=fly(E,cv,by+dy,p,ks)
                if H and H[0][1]==2:
                    a=out.setdefault((dt,-(dt+H[0][0])),[0,{}]); a[0]+=1
                    for s,i in H[1:]:
                        if i!=2: z=a[1].setdefault((i+1,-(dt+s)),[0,round(by+dy,3),round(p,3)]); z[0]+=1; break
    for k,v in sorted(out.items(),key=lambda a:(a[0][1],a[0][0])):
        if 41<=k[1]<=48: print('throw',k[0],'S3 h',k[1],'cells',v[0],{a:b for a,b in sorted(v[1].items())})
