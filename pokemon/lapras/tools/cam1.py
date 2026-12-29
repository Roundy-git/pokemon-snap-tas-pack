import sys,shutil,math,os; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from emun import *; from c2 import pokes,snap; from bot import Bot
from PIL import Image,ImageDraw
e=Emu('/tmp/w/snap.z64','c1'); shutil.copy('/tmp/w/b0.st',e.R+'state/'); B=Bot(e); M=0x80366BA4; sh=[]
def cb(e):
    if e.f==2: e.load('b0.st')
    if e.f<4: return
    ls=e.w(0x80040CF4); b=4096
    if ls>700: e.ww(0x802CCDFC,1)
    if ls in(840,841): b|=0x100
    e.btn.value=b; q=e.w(M+8); mt=(e.w(q)+e.rf(M)) if q>>24==0x80 else 0
    if ls>1000:
        for p in pokes(e):
            if p['id']==131 and p['flags'] and p['ud'][0x24]>5 and p['ud'][0x22]==2: e.ww(e.w(p['obj']+0x58)+0x90,2)
    if (0.6<mt<.82 and e.f%6==0) or (1.3<mt<1.95 and e.f%9==0) or (2.5<mt<3.3 and e.f%9==0):
        f='/tmp/w/sh/c1_%d.png'%e.f; e.shot(f); S=snap(e); L=[(p['ud'][0x22],round(p['t']),p['flags'],round(math.degrees(math.atan2(p['P'][0]-S['eye'][0],p['P'][2]-S['eye'][2])))) for p in S['p'] if p['id']==131]
        sh.append((f,'%d ls%d mt%.2f v%d %s'%(e.f,ls,mt,math.degrees(B.view(S)[0]),L)))
    if mt>3.35: e.stop()
e.run(cb)
n=len(sh); W=6; o=Image.new('RGB',(W*320,(n+W-1)//W*240))
for i,(f,t) in enumerate(sh):
    im=Image.open(f).convert('RGB').resize((320,240)); d=ImageDraw.Draw(im); d.text((3,3),t[:30],fill=(255,255,0)); d.text((3,14),t[30:],fill=(255,255,0)); o.paste(im,(i%W*320,i//W*240))
o.save('/srv/lp/c1.jpg'); print(n)
