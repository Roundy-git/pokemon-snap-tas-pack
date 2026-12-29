# ra.py startworld tag secs init seed T0 : anneal everything with the real picture score; the aim (offset from the main one) is part of the search
from psr import *
MP=float(os.environ.get('MP','0'))
def view(z,o):
    e=eye(z); v=z.v[3]; y,p=angles(e,(v.x,v.y+45,v.z)); return e,y+o[0],p+o[1]
def quick(z,o,full=0):
    s,m=scene(z); e,y,p=view(z,o); f=lambda a,b:fast(s,e,at_of(e,y+a,p+b),m).total
    q=f(0,0); best=(q,o)
    for a,b in ((.02,0),(-.02,0),(0,.02),(0,-.02)) if full else ():
        q=f(a,b)
        if q>best[0]: best=(q,(o[0]+a,o[1]+b))
    return best
if __name__=='__main__':
    s,tag,secs,init,seed,T0=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],int(sys.argv[5]),float(sys.argv[6]); rg=random.Random(seed*771+int(time.time())); w=ldb(open(s,'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(init%seed if '%' in init else init,'rb')); R,ag=I[1],I[2]
    z=fin(w,R,ag); b=shot(z); e=eye(z); y,p=angles(e,(z.v[3].x,z.v[3].y+45,z.v[3].z)); o=(b[1]-y,b[2]-p); PN=lambda z,Q:300*z.nrand+8*len(Q)+MP*max(0,z.c.m-.354)
    cur=quick(z,o)[0]-PN(z,R); best=(cur,R,ag,o); t0=time.time(); ev=0; st0=round(cur)
    while time.time()-t0<secs:
        f=(time.time()-t0)/secs; T=T0*(1-f)**2+4; Q=list(R); ag2=ag; o2=o; u=rg.random(); sz=1-f
        if u<.12: k=rg.choice([.004,.015,.04]); o2=(o[0]+rg.gauss(0,k),o[1]+rg.gauss(0,k))
        else:
            i=min(len(Q)-1,int(len(Q)*rg.random()**.5)); Q[i]=mut(Q[i],sz*rg.random(),rg)
            if rg.random()<.2: i=rg.randrange(len(Q)); Q[i]=mut(Q[i],sz,rg)
            if u<.16: ag2=rg.choice([28.,29.,30.,31.])
            elif u<.20 and len(Q)<12: j=rg.randint(max(0,len(Q)-4),len(Q)); Q.insert(j,(rg.choice([0,1,2,8]),rg.randint(4,25),rg.randint(-80,80),rg.randint(-80,80),0x8000,0,-rg.randint(1,4)))
            elif u<.24 and len(Q)>4: j=rg.randrange(len(Q)); Q.pop(j) if Q[j][4]!=0x4000 else 0
        ev+=1; z=fin(w,Q,ag2)
        if z is None or z.nrand>2 or z.v[4].st==HID or z.v[5].st==HID: continue
        q,o2=quick(z,o2,rg.random()<.3); v=q-PN(z,Q)
        if v>=cur or rg.random()<math.exp((v-cur)/T): cur,R,ag,o=v,Q,ag2,o2
        if v>best[0]: best=(v,Q,ag2,o2)
    z=fin(w,best[1],best[2]); b=shot(z); print(seed,'start',st0,'BEST',round(best[0]),'REAL',b[0],'ev',ev,'n',len(best[1]),'ag',best[2],'m %.4f'%z.c.m,'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z),flush=True); pickle.dump((b[0]-300*z.nrand,)+best[1:],open('ra_%s_%d.p'%(tag,seed),'wb'))
