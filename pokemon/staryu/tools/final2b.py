from final1 import *
HOV={1:(13443,-5408,13178),2:(10916,-4896,12307)}
PLIM=.70
def plan(D,n,iv,sp,b_,L2,m1vis=4.9685,extra1=0):
    RATE.update({k:D['rate'][k] for k in (1,2)} if len(D['stars'])==3 and D['rate'][1]>.03 else {})
    c=load(D); s=D['sm']; pd=s; phi=D['phi']; lat=D['lat']; S={}
    for k,q in D['stars'].items(): S[k]=['app' if k==3 else 'hov',q['x'],q['z'],q['yaw'],q['at'],q['y']-gnd(q['x'],q['z'])[1],0,0.,(q['x'],q['z'])]
    for k in (1,2): S[k][1]=HOV[k][0]; S[k][2]=HOV[k][2]; S[k][5]=HOV[k][1]-gnd(HOV[k][0],HOV[k][2])[1]
    j=sp[1]; jl=lat if j else 1-lat; dv=(sp[3]-sp[4])*jl; L1=None; w=0; info={}
    for i in range(n):
        X.cstep(ct.byref(c),s,lat); s=pd; pd=D['sR'] if any(a<=i<b for a,b in iv) else D['sm']; phi-=math.radians(4); e=rail(c.blk,c.m,lat); m=c.blk+c.m
        if i==n-1: e=e+dv
        for k,q in S.items():
            if q[0]=='hov':
                q[3]+=RATE[k]; dx,dz=e[0]-q[1],e[2]-q[2]
                fc=abs(math.cos(q[3]-math.atan2(dx,dz)))>.6
                if k==2 and i>=L2 and fc and math.atan2(HOV[2][1]+175-e[1]-100,math.hypot(dx,dz))<PLIM or k==1 and m>=m1vis and fc and (w:=w+1)>extra1: q[0]='app'; q[4]=0; info[k]=i
                continue
            q[8]=(q[1],q[2]); q[4]+=.7; tgt=100 if q[0]!='orb' else -50
            def tstep(tx,tz,sp):
                dx,dz=tx-q[1],tz-q[2]; d=math.hypot(dx,dz)
                if d<sp: return True
                ty=math.atan2(dx,dz); q[1]+=sp*dx/d; q[2]+=sp*dz/d; w_=(ty-q[3]+math.pi)%(2*math.pi)-math.pi; q[3]+=max(-.1,min(.1,w_)); return math.hypot(tx-q[1],tz-q[2])<sp
            if k!=3: q[3]+=RATE[k]
            if q[0]=='app':
                if k==3: q[3]=math.atan2(e[0]-q[1],e[2]-q[2])
                tstep(e[0],e[2],19.8); d=math.hypot(e[0]-q[1],e[2]-q[2])
                if d<500 and i<n-1:
                    if k==3: return None
                    q[0]='wait'; q[7]=math.atan2(q[1]-e[0],q[2]-e[2]); info[k,'w']=i
            else:
                az=phi+(k-1)*math.pi/9; ox,oz=e[0]+500*math.sin(az),e[2]+500*math.cos(az)
                if q[0]=='orb': q[1],q[2]=ox,oz
                elif q[0]=='join':
                    if tstep(ox,oz,39.6): q[0]='orb'; info[k,'o']=i
                else:
                    q[1]=e[0]+500*math.sin(q[7]); q[2]=e[2]+500*math.cos(q[7]); v=(phi-q[7])%(2*math.pi)-2*math.pi
                    if -math.pi/36<v<0: q[0]='join'
            df=q[5]-tgt; q[5]=tgt if abs(df)<20 else q[5]-math.copysign(20,df)
    if any(S[k][0]=='hov' for k in S): return None
    E=(e[0],e[1]+100,e[2]); out=[]; S[2][4]+=.7
    for k in (1,2,3):
        q=S[k]; g=gnd(*q[8])[1]; out.append((q[1],g+q[5],q[2],q[3],0,q[4]%93,q[0],math.hypot(q[1]-E[0],q[2]-E[2])))
    return E,out,phi%(2*math.pi),info
def ev2(a):
    D,b_,sp,n,iv=a; R=None
    for L2 in (60,70,80,90,100,110,120,130):
        r=plan(D,n,iv,sp,b_,L2)
        if r is None: return None
        E,st_,phi,info=r; q=best(E,st_,90,main=2)
        if R is None or q[0]>R[0]: R=(q[0],b_,sp[0],sp[1],n,iv,L2,phi,q[1],q[2],q[3][1],q[3][2][:,3].tolist(),[(x[6],round(x[7]),round(x[3]%6.283,2),round(x[5],1)) for x in st_],E,st_,info)
    return R
if __name__=='__main__':
    tag=sys.argv[1]; D=pickle.load(open('D_%s.p'%tag,'rb')); b_,m,j,n0,n1=int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); it=int(sys.argv[7]); sp=getspot(b_,m,j); t=time.time() if 0 else 0
    import time; t=time.time()
    with mp.Pool(4) as p:
        H=sum(p.map(ps,[(D,sp,b_,n0,n1,s+1,it,2+s%3) for s in range(12)],1),[]); H=list({(n,tuple(map(tuple,iv))):0 for n,iv in H}); print(tag,b_,m,'hits',len(H),round(time.time()-t),'s',flush=True)
        if len(sys.argv)<9: 
            r=[x for x in p.map(ev2,[(D,b_,sp,n,iv) for n,iv in H],4) if x]; r.sort(key=lambda x:-x[0]); print('valid',len(r),round(time.time()-t)); pickle.dump(r,open('G_%s_%s.p'%(tag,m),'wb'))
            for x in r[:8]: print('%.0f n%d %s L2 %d phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[7],x[8]%6.283,x[9],x[10]+1,x[11]),x[12],x[15])
