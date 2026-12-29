from bot import *; import json
from sl import aim_px,SP
A3=0x80
cfg=dict(tag='0',st='c_1900.st',fl=[20,78,119],px=43.655,py=39.162,zoom=125,end=200,shoot=None,g=170,gz=500,ki=20); cfg.update(json.loads(sys.argv[1]))
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); st=dict(ix=0,iy=0,log=[],pe=None,n=0)
def cb(e):
    if e.f==5: e.load(cfg['st'])
    if e.f<12: return
    S=snap(e); q=[q for q in S['p'] if q['id']==143]; v=0
    if not q: e.btn.value=0; return
    q=q[0]; E=S['eye']; an=q['ud'][32]; t=q['t']; loc=abs(q['P'][0]-SP[0])<1; ey=ep=9
    if any(k<=e.f<k+3 for k in cfg['fl']): v|=CD
    if loc:
        at,_=aim_px(E,SP,cfg['px'],cfg['py']); d=[at[i]-E[i] for i in range(3)]; yaw=math.atan2(d[0],d[2]); pit=math.asin(d[1]/20); cy,cp=b.view(S); ey=wrap(yaw-cy); ep=pit-cp
        z=e.f>=cfg['zoom']; g=cfg['gz'] if z else cfg['g']
        if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*cfg['ki']))
        if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*cfg['ki']))
        cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
        v|=((x&255)<<16)|((y&255)<<24)
        if z: v|=0x20
        if cfg['shoot'] and e.f in range(cfg['shoot'],cfg['shoot']+2): v|=A3
    st['log'].append((e.f,E,S['at'],t,an,ey,ep,v))
    if e.f>=cfg.get('pf',cfg['zoom']-6) and loc: print(e.f,'eye',[round(x,2) for x in E],'t',round(t,2),hex(an)[-5:],'err px',round(ey*89.6,2),round(ep*89.6,2),'stick',x,y,'n',e.w(0x800AE278))
    e.btn.value=v
    if e.f==cfg.get('sv',-1): e.save('near_'+cfg['tag']+'.st')
    if e.f in cfg.get('shots',[]): e.shot(f'/tmp/w/rp{cfg["tag"]}_x_{e.f:05d}.png')
    if e.f>cfg['end']:
        out=[]
        for i in range(60):
            p=e.rd(0x800B0598+i*0x3a0,0x3a0)
            if any(struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143 for k in range(12)) and p[0]<16: out.append(p)
        pickle.dump((cfg,out,st['log']),open(f'/tmp/w/rp_{cfg["tag"]}.p','wb')); print('photos',len(out)); e.stop()
e.run(cb)
