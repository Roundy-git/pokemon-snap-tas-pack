import sys,json,shutil,math; from emu import *; from c2 import *; from bot import Bot
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); B=Bot(e); D=math.pi/180
def setp(p,x,y,z):
    c=e.w(e.w(p['obj']+0x48)+0x4c)+4
    for k,v in((0,x),(4,y),(8,z)): e.ww(c+4+k,struct.unpack('>I',struct.pack('>f',v))[0])
def cb(e):
    if e.f==2: shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); e.load(a['load'])
    if e.f<8: return
    S=snap(e); eye=S['eye']; b=0
    g=sorted([p for p in S['p'] if p['id']==88],key=lambda p:p['obj'])
    if len(g)>1 and e.f>150:
        if e.f==400: setp(g[0],a["g1"][0],1000.,a["g1"][1]); pass
        T=g[0]["P"]; d=[T[i]-eye[i] for i in range(3)]; d[1]+=70; h=math.hypot(d[0],d[2])
        yaw=math.atan2(d[0],d[2])-8*D; pit=math.atan2(d[1],h)-10*D
        b,ey,ep=B.aim(S,yaw,pit)
        if e.f>200: b|=0x20
        cy,cp=B.view(S); hd=(eye[1]-1000)/math.tan(max(.05,-(cp-9*D))); q=cy-2*D
        P=[eye[0]+hd*math.sin(q),1000.,eye[2]+hd*math.cos(q)]
        if e.f==400: setp(g[1],-190.,1000.,935.)
        if e.f%a['every']==0 and e.f>=a['from']: print(e.f,'eye',[round(x) for x in eye],'g1',[round(x) for x in T],'float',[round(x,1) for x in g[1]['P']],'d',round(hd),'err',round(ey/D,1),round(ep/D,1),flush=True)
    e.btn.value=b
    if e.f>=a['from'] and e.f%a['every']==0: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if e.f>=a['end']: e.stop()
e.run(cb)
