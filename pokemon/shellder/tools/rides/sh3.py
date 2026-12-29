from r1 import *
import numpy as np
sys.path.insert(0,'/tmp/sh/s'); import bnc
# shoot from saved state N (k3 about 60): throw 1 at S3's step n1 aimed at (y1,p1) crosshair, throw 2 at n2 aimed (y2,p2), zoom at n2+2, photo at S3 step P aimed (yf,pf)
def sol(E,cv,i,ks,hit=None,dy=0,dp=0,n=60):
    """crosshair yaw/pitch so the item passes the centre of Shellder i (0-2) ; ks steps of S1..S3 at press"""
    b=None
    for s in range(6,45):
        c=bnc.cen(i,ks[i]+s); d=c-np.array(E); d=d/(.5*s); d[1]+=0.6*(s-1)/2*1.0; u=d-np.array(cv); m=abs(np.linalg.norm(u)-50)
        if b is None or m<b[0]: b=(m,s,math.atan2(u[0],u[2]),math.asin(max(-1,min(1,u[1]/np.linalg.norm(u)))))
    return b
def shoot(g,N,n1,n2,PH,A1=None,A2=None,VF=None,btn=('A','A'),png=None,cap=60,zc=64,log=False,na=30,rows=None,zl=None,hb=None):
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; R=dict(N=N); L=[]; hit={}; zk=0; base={}; Ep=None; HS=[]; L2=[]; t0=time.time()
    K=lambda i:g.T-g.ev[i][0] if i in g.ev else -99
    while time.time()-t0<40:
        g.watch(); k3=K(3); ks=[K(1),K(2),k3]; E,ya,pa=aim(g.e); E=np.array(E); T=g.T
        HS.append((E.copy(),T)); o=next((h for h in reversed(HS) if T-h[1]>=6),HS[0]); cv=(E-o[0])/max(1,T-o[1]); Ep=(E,T)
        for i in (1,2,3):
            m=mon(g,i) if i in g.ev else None
            if m:
                d=wr(m['yaw']-K(i)*math.pi/90)
                if i not in base: base[i]=d
                if i not in hit and abs(wr(d-base[i]))>.2: hit[i]=(k3,T)
        if rows is not None and k3>=PH-9:
            rows.append(dict(k=[K(i) for i in (1,2,3,4)],q=g.q()[0],l=g.q()[1],E=[float(z) for z in E],T=T,at=mon(g,3)['at'],view=view(g.e)[1:],P={i:(m['x'],m['y'],m['z'],m['yaw'],m['at']) for i in (1,2,3,4) if i in g.ev for m in [mon(g,i)] if m},hit={i:T-a[1] for i,a in hit.items()}))
        if k3>=PH: break
        if k3<n1-na:
            r=n1-k3; b=sol(E+cv*r,cv,2,[k+r for k in ks]); _,v=drive(px,py,0,b[3]+(A1 or (0,0))[1]-pa,cap=cap,k=300,ac=5); x=px*.8; bt='R'
            if hb is not None: x,_=drive(px,py,wr(fol.cyaw(g.q()[0])+hb-view(g.e)[1]),0,cap=cap,k=400,ac=5)
            x=x if abs(x)>6 else 0
        elif k3<n1:
            # predicted solution at n1 from the current motion
            r=n1-k3; b=sol(E+cv*r,cv,2,[k+r for k in ks]); ty,tp=(b[2]+(A1 or (0,0))[0],b[3]+(A1 or (0,0))[1]); x,v=drive(px,py,wr(ty-ya),tp-pa,cap=cap,k=300,ac=5); bt='R'
        elif 't1' not in R: R['t1']=(k3,round(ya,3),round(pa,3),E.round(1).tolist(),cv.round(2).tolist(),ks); R['s1']=sol(E,cv,2,ks); x,v=0,0; bt='R '+btn[0]
        elif zl and zl[0]<=k3<zl[1]:
            _,y,p=view(g.e); bt='Z R'; x=v=0; m=mon(g,1); r=max(1,n2-k3); b=sol(E+cv*r,cv,0,[k+r for k in ks]); tyy,tpp=b[2],b[3]-.155
            if zl[2] is not None and k3>=zl[0]+3:
                ex=-wr(tyy-y)/.0003125; ey=(tpp-p)/.0001875; x=max(-zl[2],min(zl[2],ex*.35)); v=max(-zl[2],min(zl[2],ey*.35)); x=max(px-9,min(px+9,x)); v=max(py-9,min(py+9,v)); x=x if abs(x)>=7 else 0; v=v if abs(v)>=7 else 0
        elif k3<n2:
            r=n2-k3; b=sol(E+cv*r,cv,0,[k+r for k in ks]); ty,tp=(b[2]+(A2 or (0,0))[0],b[3]+(A2 or (0,0))[1]); x,v=drive(px,py,wr(ty-ya),tp-pa,cap=cap,k=300,ac=5); bt='R'
        elif 't2' not in R: R['t2']=(k3,round(ya,3),round(pa,3),E.round(1).tolist(),cv.round(2).tolist(),ks); R['s2']=sol(E,cv,0,ks); x,v=0,0; bt='R '+btn[1]
        else:
            _,y,p=view(g.e); bt='Z R'; x=v=0
            if zk>=1 and VF:
                ex=-wr(VF[0]-y)/.0003125; ey=(VF[1]-p)/.0001875; x=max(-zc,min(zc,ex*.35)); v=max(-zc,min(zc,ey*.35)); x=max(px-9,min(px+9,x)); v=max(py-9,min(py+9,v)); x=x if abs(x)>=7 else (math.copysign(7,ex) if abs(ex)>5 else 0); v=v if abs(v)>=7 else (math.copysign(7,ey) if abs(ey)>5 else 0)
            zk+=1
        if log: L.append((k3,round(ya,3),round(pa,3),[(z['id'],[round(c) for c in z['p']]) for z in items(g.e)],int(x),int(v)))
        L2.append((T,k3,g.q()[0],g.q()[1],wr(view(g.e)[1]-fol.cyaw(g.q()[0])),bt)); px,py=x,v; g.step(bt,x,v)
    _,y,p=view(g.e); R.update(k=[K(i) for i in(1,2,3,4)],q=g.q(),view=(round(y,4),round(p,4)),hit={i:(a[0],g.T-a[1]) for i,a in hit.items()},at=mon(g,3)['at'],E=[round(z,1) for z in Ep[0]],T=g.T,L=L)
    R['L2']=L2
    if rows is not None: R['rows']=rows; R['inp']=list(g.inp); return R
    g.step('Z A R'); g.step('Z A R')
    for _ in range(6): g.step('Z R')
    R['b']=bytes(g.e.rd(0x800B0598,0x3a0)); R['inp']=list(g.inp)
    if png: g.e.shot(png)
    return R
if __name__=='__main__' and sys.argv[1] not in('full','rnd'):
    g=G1('sh1',112); sys.path.insert(0,'/srv/bz/score'); from score import prun
    if sys.argv[1]!='-': c=eval(sys.argv[1]); lg,o=ride(g,*c[:4],'H',h0=c[4] if len(c)>4 else 0,sv=(60,61),kend=45,secs=50)
    N='H_60' if os.path.exists('st/H_60.p') else 'H_61'
    for J in eval(sys.argv[2]):
        r=shoot(g,N,**J,log=True); s=prun([r['b']],n=1)[0]; print(J,'t1',r.get('t1'),[round(z,3) for z in r['s1']] if 's1' in r else '','\n  t2',r.get('t2'),[round(z,3) for z in r['s2']] if 's2' in r else '','\n  hit',r['hit'],'k',r['k'],'q %.4f'%r['q'][0],r['view'],'at',r['at'],r['E'],'score',s['score'],s['same'],s['clr'][:4],s['pic'][:2],flush=True); pickle.dump(r,open('sh1.p','wb'))
    g.e.close()

if __name__=='__main__' and sys.argv[1]=='full':
    w=int(sys.argv[2]); tag=sys.argv[3]; g=G1('fu%s%d'%(tag,w),112); t0=time.time(); R=[]
    for j,(c,kw) in enumerate(eval(sys.argv[4])):
        if j%4!=w or time.time()-t0>85: continue
        nm='%s%d'%(tag,j); [os.remove('st/%s_%d.p'%(nm,z)) for z in (60,61) if os.path.exists('st/%s_%d.p'%(nm,z))]
        ride(g,*c[:4],nm,h0=c[4],h2=c[5],sv=(60,61),kend=45,secs=40); N='%s_60'%nm if os.path.exists('st/%s_60.p'%nm) else '%s_61'%nm
        r=shoot(g,N,**kw); r['cfg']=(c,kw); pickle.dump(r,open('st/%s.f'%nm,'wb')); print(j,c,kw.get('n1'),'k',r['k'],'q %.4f l %.3f'%r['q'],'hit',r['hit'],'at',r['at'],'E',r['E'],'%.0fs'%(time.time()-t0),flush=True)
    g.e.close()

if __name__=='__main__' and sys.argv[1]=='rnd':
    import random
    w=int(sys.argv[2]); tag=sys.argv[3]; g=G1('rn%s%d'%(tag,w),112); t0=time.time(); random.seed(int(sys.argv[4])*10+w); B=eval(sys.argv[5]) if len(sys.argv)>5 else None; n=0
    while time.time()-t0<92:
        if B:
            c=list(random.choice(B)); c[1]+=random.choice([-3,-2,-1,0,0,1,2,3]); c[2]+=random.gauss(0,.07); c[3]=c[3]+random.gauss(0,.07); c[4]=int(c[4]+random.choice([-3,0,0,3])); c[5]+=random.choice([-2,-1,0,0,1,2]); c[6]+=random.choice([-1,0,1])
        else: c=[random.choice(['K1L42','K1L46','K1L50','K1L54','K1L58','K1L64']),random.randint(5,60),random.uniform(.7,1.3),random.uniform(0,.6),random.randint(20,34),random.randint(94,99),random.randint(150,154)]
        nm='rn%s%d'%(tag,w); [os.remove('st/%s_%d.p'%(nm,z)) for z in (60,61) if os.path.exists('st/%s_%d.p'%(nm,z))]
        try:
            ride(g,c[1],c[2],500,60,nm,h2=c[3],sv=(60,61),kend=45,secs=30,ks=c[0]); N='%s_60'%nm if os.path.exists('st/%s_60.p'%nm) else '%s_61'%nm
            r=shoot(g,N,n1=c[5],n2=c[6],PH=173,VF=(1.25,-.1),na=c[4],rows=[]); r['cfg']=c; r['pre']=pickle.load(open('st/%s.p'%N,'rb'))[0]; pickle.dump(r,open('st/%s_%s_%d_%d.f'%(tag,sys.argv[4],w,n),'wb')); n+=1
        except Exception as x: print('x',c,repr(x)[:80])
    print(w,n,'rides'); g.e.close()
