# real controller inputs. json: tag load fl:[frames] look zoom shoot yaw pit end (rel frames absolute)
import sys,json,shutil,os; from bot import *
def go(a):
    tag=a['tag']; e=Emu('/tmp/w/snap.z64','re'+tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); L=[]; M=0x80366BA4; b=Bot(e); st={'n0':None}
    def yw(p):
        s=e.w(e.w(p['obj']+0x48)+0x4c); k=e.rd(s,3); c=s+4
        for t in k:
            if t==2: return e.rf(c+12)
            c+=0x10 if t in(1,3) else 0
    def cb(e):
        if e.f==4: e.load(a['load']); return
        if e.f<8: return
        S=snap(e); v=0
        if any(x<=e.f<x+3 for x in a['fl']): v|=0x400
        cy,cp=b.view(S); 
        if e.f>=a['look']:
            z=e.f>=a['zoom']; ey=wrap(a['yaw']-cy); ep=a['pit']-cp
            if z: v|=0x20
            if e.f<a['look']+a.get('coarse',40) or abs(ey)>.15 or not z: q,_,_=b.aim(S,a['yaw'],a['pit']); v|=q
            else:
                g=a.get('gz',400); lim=60
                def ax(er,axn):
                    if abs(er)<a.get('tol',.0012): return 0
                    x=max(-lim,min(lim,-er*g)); m=a.get('mn',9)
                    return int(math.copysign(max(m,abs(x)),x))
                x=ax(ey,0); y=ax(ep,1); v|=((x&255)<<16)|((y&255)<<24)
        if any(x<=e.f<x+2 for x in a.get('shoot',[])): v|=0x80
        e.btn.value=v
        g=[(p['P'],yw(p),p['t'],p['ud'][32]) for p in S['p'] if p['id']==75 and 1000<p['P'][0]<3000 and p['P'][1]<-500 and abs(p['P'][2])<2500]
        L.append((e.f,e.rf(M),e.rf(M+4),S['eye'],(cy,cp),g,e.rf(0x802D2BF4),e.w(0x802D2C08)))
        if e.f in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
        if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
        if e.f>=a['end']: st['ph']=e.rd(0x800B0598,0x3a0*60); e.stop()
    e.run(cb); return L,st['ph']
if __name__=='__main__':
    a=json.loads(sys.argv[1]); L,ph=go(a); pickle.dump((a,L,ph),open(f"/tmp/w/re_{a['tag']}.p",'wb'))
    n=sum(any(ph[i*0x3a0:(i+1)*0x3a0]) for i in range(60)); print(a['tag'],'photos',n)
    ev=a.get('ev',0)
    for l in L:
        if (ev and l[0]%ev==0) or (l[5] and any(abs(g[2]-12.3)<.35 for g in l[5]) and l[7]==3 and l[1]>.35): print(l[0],round(l[1],4),round(l[2],3),[round(x,1) for x in l[3]],[round(x,4) for x in l[4]],[(round(math.degrees(g[1])%360,1),round(g[2],1)) for g in l[5]],round(math.degrees(l[6]),2),l[7])
