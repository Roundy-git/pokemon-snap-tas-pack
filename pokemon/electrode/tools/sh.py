import json; from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a.get('load','t820.st'),e.R+'state/'); shutil.copytree if 0 else None
M=0x80366BA4; PH=0x800B0598; T=T2(e); B=Bot(e); u0=[None]; t0=time.time(); RUN=a['runs']
if a.get('cpo'):
    h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(a['cpo'])))
def mov(e,f):
    if f>=a['mov']: e.shot('/tmp/w/mov/%s_%05d.jpg'%(tag,e.f))
st={}; OUT=[]
def trk(S,yaw,p):
    cy,cp=T.cur(S); ey=wrap(yaw-cy); ep=p-cp
    T.ix=max(-70,min(70,T.ix+ey*50)) if abs(ey)<.2 else 0
    T.iy=max(-70,min(70,T.iy+ep*50)) if abs(ep)<.2 else 0
    cl=lambda v:int(max(-80,min(80,v))); x=cl(-(ey*300+T.ix)); y=cl(-(ep*300+T.iy)); return ((x&255)<<16)|((y&255)<<24),ey,ep
AP=(-15.67,-10,1132.83)
def new():
    st.clear(); st.update(r=dict(RUN[len(OUT)]),f0=e.f,thr=None,ix=0.,iy=0.,log=[],hit=None); T.ix=T.iy=0; e.btn.value=0; e.load(a.get('load','t820.st'))
def cb(e):
    if e.f==2: new(); return
    if e.f<3 or not st or e.f-st['f0']<2: return
    r=st['r']; S=snap(e); u=e.w(0x80040CF4)
    if 'u' not in st: st['u']=u; st['ph']=e.rd(PH,60*0x3a0)
    f=a.get('base',820)+(u-st['u'])/2; v=0; b=e.w(M+8); mt=(e.w(b) if b>>24==0x80 else -1)+e.rf(M)
    if f<r['X'] and not (r.get('gap') and r['gap']<=f<r['gap']+r.get('gn',1)): v|=0x1000
    if a.get('savef')==f: e.save('t780.st')
    if f<a.get('start',820):
        e.btn.value=0x1000 if f>=5 else 0
        if a.get('mov'): mov(e,f)
        return
    AO=[p for p in S['p'] if p['id']==101 and abs(p['P'][0]+15.67)<60 and abs(p['P'][2]-1132)<60]
    if AO and AO[0]['ud'][32]==0x8017cab0 and st['hit'] is None: st['hit']=f; st['ht']=AO[0]['t']
    if st['thr'] is None or f<st['thr']+4:
        q=T.solve(S,[AP[0],AP[1]+r.get('dy',60),AP[2]])
        if q:
            w,ey,ep=trk(S,*q); v|=w
            if r.get('dbg') and f%6==0: print(f,round(mt,4),[round(z) for z in S['eye']],'want',[round(z,3) for z in q],'err',round(ey,3),round(ep,3),'view',[round(z,3) for z in B.view(S)],hex(w))
            if st['thr'] is None and f>=r['T'] and abs(ey)<r.get('tol',.03) and abs(ep)<r.get('tol',.03): st['thr']=f
        if not q and r.get('dbg') and f%6==0: print(f,'nosol',[round(z) for z in S['eye']])
        if st['thr'] is not None and f<st['thr']+3: v|=r.get('btn',0x40)
    else:
        y,p=B.view(S); z=f>=r.get('z',935); ty,tp=r['aim']; ey=wrap(ty-y); ep=tp-p; g=600 if z else 170
        if abs(ey)<.08: st['ix']=max(-40,min(40,st['ix']+ey*r.get('ki',20)))
        if abs(ep)<.08: st['iy']=max(-40,min(40,st['iy']+ep*20))
        cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); yy=cl(-ep*g-st['iy']); v|=((x&255)<<16)|((yy&255)<<24)|(0x20 if z else 0)
        if r['A']<=f<r['A']+3: v|=0x80
        if f%20==0 or 990<f<1004: st['log'].append((f,round(mt,4),round(e.rf(M+4),3),round(y,4),round(p,4)))
    e.btn.value=v
    if a.get('mov'): mov(e,f)
    if r.get('shot') and f%r['shot']==0: e.shot('/tmp/w/sh/%s_%05d.png'%(tag,f))
    if f>=r['A']+14:
        n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]]; OUT.append(dict(r=r,thr=st['thr'],hit=st['hit'],log=st['log'],ph=n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None,mt=mt))
        if len(OUT)>=len(RUN) or time.time()-t0>a.get('tmax',70): e.stop(); pickle.dump(OUT,open('/tmp/w/%s.so'%tag,'wb'))
        else: new()
e.run(cb)
