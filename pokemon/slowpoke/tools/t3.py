from t1 import *
# args tag target x z mt  events "dt:btn,..." after the throw
tag=sys.argv[1]; T=(float(sys.argv[2]),0,float(sys.argv[3])); mt=float(sys.argv[4]); ev=[(int(a.split(':')[0]),a.split(':')[1]) for a in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5] else []
e=Biz(tag,secs=112); e.step(); e.load('/srv/bz/w/r1N_2800.State'); e.c={}; e.log=[]; x=y=0.; thr=None; t0=time.time(); lk=None; n=0; hold=0; hb=''; fish=0
while time.time()-t0<100:
    s=st(e); m=s['k']+s['p']; b=''
    if thr is None and m>mt-.07:
        w=solve(e,s,T); cy,cp=cur(e,s['E']); ey,ep=(wrap(w[0]-cy),w[1]-cp) if w[1] is not None else (wrap(w[0]-cy),.7-cp)
        wx=max(-60,min(60,-ey*110)); wy=max(-60,min(60,ep*110)); wx+=math.copysign(12,wx) if abs(ey)>.01 else 0; wy+=math.copysign(8,wy) if abs(ep)>.01 else 0
        x+=max(-6,min(6,wx-x)); y+=max(-6,min(6,wy-y))
        if m>=mt and w[1] is not None and abs(ey)<.02 and abs(ep)<.02: thr=n; hold=3; hb='A'; print('throw',n,s['T'],round(m,3))
    else: x-=max(-6,min(6,x)); y-=max(-6,min(6,y))
    if thr is not None and ev and n-thr>=ev[0][0]: hb=ev.pop(0)[1]; hold=3
    if hold: b=hb; hold-=1
    e.step(b,int(round(x)) if abs(x)>=7 else 0,int(round(y)) if abs(y)>=7 else 0); n+=1
    if thr is not None and (n-thr)%4==0:
        q=[p for p in pokes(e,(79,80)) if p['P'][0]+s['W'][0]>5000 and p['P'][2]+s['W'][2]>-3000]
        G_=[s['E'][i]+s['W'][i] for i in range(3)]; dy=math.degrees(wrap(math.atan2(E2[0]-G_[0],E2[2]-G_[2])-s['yaw'])); D=math.hypot(E2[0]-G_[0],E2[2]-G_[2])
        if q:
            p=q[0]; k=p['ud'][32]
            if k!=lk or (n-thr)%160==0: 
                if k!=lk and k in(0x8018df00,0x80190ff0,0x8018cb70): e.save('/srv/bz/w/%s_%x.State'%(tag,k&0xfffff)); pickle.dump(list(e.log),open('/srv/bz/s/%s_%x.log'%(tag,k&0xfffff),'wb'))
                lk=k; print('S2',n,s['T'],'m',round(m,3),'lat',round(s['lat'],2),hex(k),p['id'],[round(p['P'][i]+s['W'][i]) for i in range(3)],'E2 off yaw',round(dy,1),'dist',round(D),flush=True)
            if k==0x8018cb70: 
                fish+=1
                if fish in(2,14,23): e.shot('/srv/bz/w/%s_f%d.png'%(tag,fish))
            if k==0x801893b0: break
    if m>2.97: break
print('end',n,m,time.time()-t0); e.close()
