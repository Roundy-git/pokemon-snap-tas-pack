# argv: json; second-loop approach. cfg: st, off (main=f+off), fl(list,main), px,py, zoom(main), cpo, plan, sh
from ns import *; from sl import aim_px
cfg=dict(st='s5.st',off=1790,fl=[1831],px=43.6,py=39.2,zoom=2074,cpo=1,plan={},sh=0,tag='x'); cfg.update(json.loads(sys.argv[1])); P={int(k):v for k,v in cfg['plan'].items()}
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); hh=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(hh)); e.core.ConfigSetParameter(hh,b'CountPerOp',1,C.byref(C.c_int(cfg['cpo'])))
st=dict(ix=0,iy=0,pa=None,pt=0,loops=0,k=None); T=[]; vi=[]
def cb(e):
    if e.f==5: e.load(cfg['st'])
    if e.f<8: return
    f=e.f+cfg['off']; S=snap(e); q=[q for q in S['p'] if q['id']==143]; v=0
    if any(k<=f<k+3 for k in cfg['fl']): v|=CD
    if not q: e.btn.value=v; return
    q=q[0]; an=q['ud'][32]; t=q['t']; loc=abs(q['P'][0]-SP[0])<1; E=S['eye']; vi.append(e.w(0x800994CC))
    if an!=st['pa'] or t<st['pt']-.01: 
        print('main',f,hex(an)[-5:],'t',round(t,2),'x',round(E[0],1),'loc',loc,flush=True)
        if an==0x8017bb20: st['loops']+=1
    st['pa']=an; st['pt']=t; x=y=0
    n=round((t-25.0)/.4) if an==0x8017bb20 and st['loops']==cfg.get('loop',2) else -99
    if loc and f>=1960:
        z=f>=cfg['zoom']
        if n<-13:
            at,_=aim_px(E,SP,cfg['px'],cfg['py']); d=[at[i]-E[i] for i in range(3)]; cy,cp=b.view(S); ey=wrap(math.atan2(d[0],d[2])-cy); ep=math.asin(d[1]/20)-cp; g=500 if z else 170
            if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*20))
            if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*20))
            cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
        else: x,y=P.get(n,(0,0))
        v|=((x&255)<<16)|((y&255)<<24)|(0x20 if z else 0)
        if n in(cfg['sh'],cfg['sh']+1): v|=0x80
        if n==0:
            d=[S['at'][i]-E[i] for i in range(3)]; print('AT25 main',f,'t',round(t,3),'eye',E,'at',S['at'],topx(E,S['at']),flush=True)
            pickle.dump(dict(tag=cfg['tag'],cfg=cfg,E=E,y0=math.atan2(d[0],d[2]),p0=math.asin(d[1]/20),qx=-.000625,qy=-.000375,px0=topx(E,S['at'])),open(f'/tmp/w/lin_{cfg["tag"]}.p','wb'))
    e.btn.value=v
    if n>=10 or f>2260:
        ph=[p for p in[e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(2)] if any(struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143 for k in range(12)) and p[0]<16]
        pickle.dump(ph,open(f'/tmp/w/fin_{cfg["tag"]}.p','wb')); print('VI/frame',round((vi[-1]-vi[0])/(len(vi)-1),2),'photos',len(ph)); e.stop()
e.run(cb)
