# gfx ride. json: tag, hold, btn:[[ls0,ls1,mask,stick]], shots every, end mt, force
import sys,shutil,math,os,json,pickle; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from emun import *; from c2 import pokes,snap; from bot import Bot; from idx import *
from PIL import Image,ImageDraw
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64','g'+tag); src=a.get('load','b0.st'); shutil.copy('/tmp/w/'+src,e.R+'state/'); B=Bot(e); M=0x80366BA4; sh=[]; W=[]; X=dict(s=a.get('idx',[0,1])[1],i=a.get('idx',[0,1])[0]); pb=[None]; lap={}; film=[60]
def cb(e):
    if e.f==2: e.load(src)
    if e.f<4: return
    ls=e.w(0x80040CF4); b=a.get('hold',4096); q=e.w(M+8); blk=e.w(q) if q>>24==0x80 else None; mt=(blk+e.rf(M)) if blk is not None else 0
    s=e.w(0x80040F40)
    if s!=X['s']: X['i']+=walk(X['s'],s); X['s']=s
    if blk is not None and blk!=pb[0]: print('blk',blk,ls,X['i'],flush=True); pb[0]=blk
    for f0,f1,k in a['btn']:
        if f0<=ls<f1: b|=k
    e.btn.value=b
    for p in pokes(e) if blk is not None else []:
        if p['id']!=131: continue
        k=p['ud'][0x22]; v=not p['flags']; c=p['ud'][0x24]
        for (fb,l0,l1) in a.get('force',[]):
            if fb==k and l0<=ls<l1 and not v and c>3: e.ww(e.w(p['obj']+0x58)+0x90,2)
        if k not in lap or lap[k][0]!=v or c>lap[k][1]: print('lap',k,'vis' if v else 'hid',ls,round(mt,3),c)
        lap[k]=(v,c)
        if e.w(0x803AE758) and e.w(0x803AE75C)==p['obj']: W.append((ls,round(mt,3),k,round(p['t'])))
    if a.get('photos') is not None:
        n=sum(e.w(0x800B0598+0x3a0*i) not in(0,0xfe000000) for i in range(6))
    for z0,z1,ev in a.get('shots',[]):
        if z0<=ls<=z1 and e.f%ev==0:
            f='/tmp/w/sh/g%s_%d.png'%(tag,e.f); e.shot(f); sh.append((f,'%d mt%.3f v%d'%(ls,mt,math.degrees(B.view(snap(e))[0]))+' '.join('L%d:%d%s'%(p['ud'][0x22],p['t'],'h' if p['flags'] else '') for p in pokes(e) if p['id']==131)))
    if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
    if mt>a.get('end',6.3) or ls>a.get('endls',99999): e.stop()
e.run(cb); n=len(sh); w=7
if n:
    o=Image.new('RGB',(w*280,(n+w-1)//w*210))
    for i,(f,t) in enumerate(sh):
        im=Image.open(f).convert('RGB').resize((280,210)); ImageDraw.Draw(im).text((3,3),t,fill=(255,255,0)); o.paste(im,(i%w*280,i//w*210))
    o.save('/srv/lp/g%s.jpg'%tag)
r=[]
for x in W:
    if r and r[-1][3]==x[2] and x[0]-r[-1][1]<=4: r[-1][1]=x[0]
    else: r.append([x[0],x[0],x[1],x[2]])
print('focus runs [ls0,ls1,mt,beh]',r)
