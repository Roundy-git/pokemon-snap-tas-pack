from ns import *
cfg=json.loads(sys.argv[1]); P={int(k):v for k,v in cfg['plan'].items()}; tag=cfg['tag']; O1=cfg.get('o1',995); O2=0 if 'st' in cfg else O1+955
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); hh=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(hh)); e.core.ConfigSetParameter(hh,b'CountPerOp',1,C.byref(C.c_int(cfg.get('cpo',1)))); st=dict(ix=0,iy=0,cnt=0,shot=None); inp=[]; t0=time.time(); lg=[]
from sl import aim_px
def cb(e):
    if e.f==5: e.load(cfg.get('st','oak.st'))
    if e.f<10: return
    f=e.f; v=0
    if 'st' not in cfg and any(k<=f<k+3 for k in(30,150,300)): v=0x80
    if 'st' not in cfg and any(k<=f-O1<k+3 for k in(20,80,140)): v=CD
    l=f-O2
    if l>=12:
        S=snap(e); q=[q for q in S['p'] if q['id']==143][0]; E=S['eye']
        n=round((q['t']-19.4)/.4) if q['ud'][32]==0x8017bb20 and q['t']>=19 else -9
        if l in range(cfg.get('fl',59),cfg.get('fl',59)+3): v|=CD
        if n<1:
            at,_=aim_px(E,SP,cfg['px'],cfg['py']); d=[at[i]-E[i] for i in range(3)]; cy,cp=b.view(S); ey=wrap(math.atan2(d[0],d[2])-cy); ep=math.asin(d[1]/20)-cp
            z=l>=cfg['zoom']; g=500 if z else 170
            if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*20))
            if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*20))
            cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
        else: x,y=P.get(n,(0,0)); z=True
        v|=((x&255)<<16)|((y&255)<<24)|(0x20 if z else 0)
        if n in(cfg.get('sh',14),cfg.get('sh',14)+1): v|=0x80
        if l in(12,59,100,160) or n in(1,14): print('main',f,'local',l,'n',n,S['eye'],S['at'],round(q['t'],2),topx(S['eye'],S['at']),flush=True)
        if n in(14,18): e.shot(f'/tmp/w/full_{tag}_{n}.png')
        if n==14: lg.append(e.w(0x800994CC))
        if n==14:
            d=[S['at'][i]-S['eye'][i] for i in range(3)]; pickle.dump(dict(tag=tag,cfg=cfg,E=S['eye'],y0=math.atan2(d[0],d[2]),p0=math.asin(d[1]/20),qx=-.000625,qy=-.000375,px0=topx(S['eye'],S['at'])),open(f'/tmp/w/lin_{tag}.p','wb'))
        if n==25:
            ph=[e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(3)]; ph=[p for p in ph if any(struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143 for k in range(12))]
            pickle.dump(ph,open(f'/tmp/w/fin_full_{tag}.p','wb')); pickle.dump(inp,open(f'/tmp/w/inp_{tag}.p','wb')); print('photos',e.w(0x800AE278),len(ph),time.time()-t0); e.stop()
    inp.append((f,v)); e.btn.value=v
    if f>2300: e.stop()
e.run(cb)
