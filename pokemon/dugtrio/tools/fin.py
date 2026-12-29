# open-loop schedule from a state: args json {tag,load,sched:[[f,n,btn]],end}; logs mt,cp,rel yaw, dugs
import json
from bot import *; import shutil
RD={0x80166b50:'rise',0x80165250:'look',0x80165f90:'turn',0x80167220:'unb',0x80165b30:'bur'}
M=0x80366BA4
def go(a):
    tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); L=[]
    def cb(e):
        if e.f==2: e.load(a['load'])
        if e.f<4: return
        v=0
        for f,n,k in a['sched']:
            if f<=e.f<f+n: v|=k
        e.btn.value=v
        b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1; S=snap(e)
        D=[(RD.get(p['ud'][32],'?'),round(p['t'],2)) for p in S['p'] if p['id']==51 and not p['flags']&1]
        d=[S['at'][i]-S['eye'][i] for i in range(3)]
        L.append((e.f,k+e.rf(M),e.rf(M+4),math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20))),e.rf(0x80382CD0)+e.rf(0x80382CC8),S['eye'],D[:1],e.rf(M+0x24)))
        if e.f in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
        if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
        if e.f>=a['end']: e.stop()
    e.run(cb); return L
if __name__=='__main__':
    L=go(json.loads(sys.argv[1]))
    for l in L[::json.loads(sys.argv[1]).get('st',6)]: print(l[0],round(l[1],4),round(l[2],4),'yaw',round(l[3],3),round(l[4],3),'rel',round(l[5],3),l[7],round(l[8],6))
