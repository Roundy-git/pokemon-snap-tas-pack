from bb import *
UP=float(sys.argv[1]) if len(sys.argv)>1 else .745; tag=sys.argv[2] if len(sys.argv)>2 else 'i'; Dt=int(sys.argv[3]) if len(sys.argv)>3 else 14
e=BB(tag); menu(e); t0=time.time(); e.load('/srv/bz/w/cz.st'); e.log=pickle.load(open('/srv/bz/w/cz.log','rb')); e.n=n0=len(e.log)
ph='R1'; pt=e.n; sx=sy=0.; done=None; Lg=[]; cam=[]
def go(p):
    global ph,pt; print(e.n,ph,'->',p,'prog %.4f lat %.3f yaw %.1f'%(S['prog'],S['lat'],view(S)[0]),flush=True); ph=p; pt=e.n
while time.time()-t0<85:
    S=e.snap(); E=S['eye']; v=view(S); yaw=v[0]; k=e.n-pt; b='';wx=wy=0; z=S['p'].get(6); T=z['t'] if z else 0; an=hex(z['an'])[-4:] if z else ''
    if E[0]>2000: print('END',e.n); break
    by=math.degrees(math.atan2(1084.6-E[0],170.1-E[2])); bp=math.degrees(math.atan2(430-E[1],math.hypot(1084.6-E[0],170.1-E[2]))); dy=(by-yaw+180)%360-180; dp=bp-v[1]
    if ph=='R1':
        if 4<=k<8: b='C_Right'
        if k>40: go('R2')
    elif ph=='R2':
        if k<4: b='C_Right'
        if k>30 and S['lat']>.9995: go('F')
    elif ph=='F':
        if k<4: b='C_Left'
        if k>36: go('Z')
    elif ph=='Z':
        b='Z'
        if S['prog']>.695: go('ZL'); y0=yaw
    elif ph=='ZL':
        b='Z'
        if k<4 or 24<=k<28 and abs(yaw-y0)<30: b='Z C_Left'
        if k>56: go('PAN')
    elif ph=='PAN':
        b='Z'; wx=-dy*5; wy=dp*5
        if S['prog']>UP: go('OUT')
    elif ph=='OUT':
        if Dt<=k<Dt+4: b='A'
        if k>=Dt+10: go('Z2')
    elif ph=='Z2':
        b='Z'; 
        if k>30: wx=-dy*5; wy=(dp-1.2)*5
        if an=='83c0' and done is None: done=e.n; print('flame',e.n,'prog %.4f lat %.3f'%(S['prog'],S['lat'])); e.save('/srv/bz/w/fl_%s.st'%tag); pickle.dump(e.log,open('/srv/bz/w/fl_%s.log'%tag,'wb'))
        if done and 35<T<39: print('  t %.2f'%T,e.n,'prog %.4f lat %.3f'%(S['prog'],S['lat']),[round(q,1) for q in E],'err %.1f %.1f'%(dy,dp))
    wx=max(-45,min(45,wx)); wy=max(-35,min(35,wy)); sx+=max(-5,min(5,wx-sx)); sy+=max(-5,min(5,wy-sy))
    if ph in('OUT',): sx*=.6; sy*=.6
    x=int(sx) if abs(sx)>=6 else 0; y=int(sy) if abs(sy)>=6 else 0
    e.step(b,x,y); Lg.append((e.n,b,x,y,E,v,S['prog'],S['lat'],an,T))
    if e.n-n0 in(300,): e.shot('/srv/bz/w/i300.png')
    if ph=='PAN' and k==40: e.shot('/srv/bz/w/ipan.png')
    if ph=='Z2' and k in(4,60): e.shot('/srv/bz/w/iz%d.png'%k)
pickle.dump((Lg,e.log),open('/srv/bz/w/run_%s.p'%tag,'wb')); e.close()
