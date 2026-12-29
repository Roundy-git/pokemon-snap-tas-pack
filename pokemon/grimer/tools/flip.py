import sys,json,shutil,math; from emu import *; from c2 import *; from bot import Bot
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); B=Bot(e); D=math.pi/180
def setp(p,x,y,z):
    c=e.w(e.w(p['obj']+0x48)+0x4c)+4
    for k,v in((0,x),(4,y),(8,z)): e.ww(c+4+k,struct.unpack('>I',struct.pack('>f',v))[0])
def cb(e):
    if e.f==2: shutil.copy('/tmp/w/cave0.st',e.R+'state/'); e.load('cave0.st')
    if e.f<8: return
    if a.get('rev') and e.f>60: e.ww(0x8033E138,e.w(0x8033E138)|0x1E000000)
    S=snap(e); eye=S['eye']; b=0
    g=sorted([p for p in S['p'] if p['id']==88],key=lambda p:p['obj'])
    if len(g)>1 and e.f==a["at"]:
        P=g[1]["P"]; print("G2 x",P[0],"->",a["x"] if a["x"] else P[0]/256); setp(g[1],a["x"] if a["x"] else P[0]/256,P[1],P[2]); S=snap(e)
    if len(g)>1 and e.f>300:
        T=g[0]['P']; d=[T[i]-eye[i] for i in range(3)]; d[1]+=70; h=math.hypot(d[0],d[2])
        b,ey,ep=B.aim(S,math.atan2(d[0],d[2])-a['dx']*D,math.atan2(d[1],h)-a['dy']*D)
        if e.f>350: b|=0x20
        if e.f%a['every']==0 and e.f>=a['from']: print(e.f,'eye',[round(x) for x in eye],[[round(x) for x in p['P']]+[p['flags']&1] for p in g],flush=True)
    e.btn.value=b
    if e.f>=a['from'] and e.f%a['every']==0: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if e.f>=a['end']: e.stop()
if __name__=='__main__': e.run(cb)
