from take2q import *
import g as G__
OB={0xeba58:0,0xed818:1,0xef5d8:2,0xf1398:3,0xf3158:4}
MA={0x801803b0:0,0x80182400:1,0x80183180:2,0x8017e6c0:3,0x8017eb60:4,0x80184470:5,0x80185b30:6,0x80181510:7,0x80183ac0:8,0x8017eff0:9,0x80185230:10,0x801818b0:11,0x801821a0:12,0x8017f710:13}
def ldb(b): w=W3(); C.memmove(C.byref(w),b,len(b)); return w
def sqs(g): return {OB[m['o']&0xfffff]:m for m in g.mons((7,)) if m['o']&0xfffff in OB}
def hook(g):
    REC={}; f0=g.step
    def step(*a,**k):
        n=f0(*a,**k)
        if g.z is not None: REC[g.z.t]=(g.z.blk,g.last,{i:(MA.get(m['ma'],-1),m['at'],(m['x'],m['y'],m['z']),m['yaw'],m['cx'],m['loc'],m['pd'],m['tg'],m['it'],m['tan']) for i,m in sqs(g).items()},[(t['id'],t['st'],t['p'],t['v'],t['rest']) for t in g.items()])
        return n
    g.step=step; return REC
def dv(g,w):
    of=OFFW[g.z.blk]; M=sqs(g); o=[]
    for i,v in enumerate(w.v):
        if i in M: m=M[i]; o.append('%s %s an%d/%d at%.1f/%.1f d(%.1f,%.1f,%.1f) yaw%.2f'%(NMN[i],SN[v.st],MA.get(m['ma'],-1),v.an,m['at'],v.at,m['x']-of[0]-v.x,m['y']-v.y,m['z']-of[1]-v.z,(m['yaw']-v.yaw+math.pi)%(2*math.pi)-math.pi))
        elif v.st!=GONE: o.append('%s %s/none'%(NMN[i],SN[v.st]))
    return ' | '.join(o)
def sync(w,g,pr=1):
    of=OFFW[g.z.blk]; I=[t for t in g.items() if t['st']==1]; out=[]
    for x in range(8):
        t=w.it[x]
        if t.state!=1: continue
        c=[(sum(abs(p-q_) for p,q_ in zip((i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]),t.pos)),k) for k,i in enumerate(I) if i['id']==t.kind]
        if c and min(c)[0]<40:
            d,k=min(c); i=I[k]; dv_=sum(abs(p-q_) for p,q_ in zip(i['v'],t.vel))
            if d>.05 and dv_<8: t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; out.append(('item',round(d,1)))
    M=sqs(g)
    for i,v in enumerate(w.v):
        if i not in M or v.st in(HID,GONE,SWIM): continue
        m=M[i]; a_=MA.get(m['ma'],-1)
        if m['tg']==0x3568 and a_ in(0,1,2,3,4) and (v.st in(RND,WALKC) or a_!=v.an):
            v.st=RND if not(v.st==IDLE and a_==0) else IDLE; v.an=a_; v.at=m['at']; v.lt=99; v.loops=0; v.endf=0; v.push=1; v.x=m['x']-of[0]; v.z=m['z']-of[1]; v.y=m['y']; v.yaw=m['yaw']; v.path=0; out.append((NMN[i],'free',a_)); VL.offp(C.byref(w),i); continue
        if MA.get(m['ma'])==v.an and abs(m['at']-v.at)<.02:
            d=math.hypot(m['x']-of[0]-v.x,m['z']-of[1]-v.z)
            if .02<d: out.append((NMN[i],round(d,2)))
            if d<40: v.x=m['x']-of[0]; v.z=m['z']-of[1]; v.y=m['y']; v.yaw=m['yaw']
    if pr: print('   sync',out,flush=True)
    return w
