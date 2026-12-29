# force Lapras up, C-right, zoom, aim at the front one, photo; dump photo records
import sys,time,json,pickle,shutil,os,math; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from emun import *; from c2 import pokes,snap; from bot import Bot,wrap
e=Emu('/tmp/w/snap.z64','s0'); shutil.copy('/tmp/w/b5.st',e.R+'state/'); B=Bot(e); M=0x80366BA4; PH=0x800B0598; st={}; out=[]
def cb(e):
    if e.f==2: e.load('b5.st')
    if e.f<4: return
    e.ww(0x802CCE00,1); e.ww(0x802CCE04,1); b=4096
    S=snap(e); mt=(e.w(e.w(M+8)) if e.w(M+8)>>24==0x80 else 0)+(e.rf(M) if e.w(M+8)>>24==0x80 else 0)
    if mt>6.3: e.stop()
    lp={p['ud'][0x22]:p for p in S['p'] if p['id']==131}
    for k,p in lp.items():
        if p['flags'] and p['ud'][0x24]>3: e.ww(e.w(p['obj']+0x58)+0x90,2)
    if 10<=e.f<13: b|=0x100
    if e.f>=60: b|=0x20
    if e.f>=75 and 5 in lp:
        P=lp[5]['P']; E=S['eye']; y=math.atan2(P[0]-E[0],P[2]-E[2]); d=math.hypot(P[0]-E[0],P[2]-E[2]); w,ey,ep=B.aim(S,y,math.atan2(P[1]+500-E[1],d),200); b|=w
        if e.f%40==0: b|=0x80
    e.btn.value=b
    if e.f%10==0: print(e.f,e.w(0x80040CF4),round(mt,3),{k:(round(p['t'],1),p['flags'],[round(q) for q in p['P']],round(p['Y'],2)) for k,p in lp.items()},[round(q) for q in S['eye']],[round(math.degrees(q)) for q in B.view(S)])
    if e.f%20==5: e.shot('/tmp/w/sh/s0_%d.png'%e.f)
    if e.f>400: e.stop()
e.run(cb)
open('/tmp/w/ph0.bin','wb').write(e.rd(PH,0x3a0*8))
