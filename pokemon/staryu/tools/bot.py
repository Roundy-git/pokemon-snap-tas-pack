from rl import *
import struct
PI=math.pi
def wr(a): return (a+PI)%(2*PI)-PI
AMPT=None
def st(e):
    c=cart(e); d=[c['at'][i]-c['eye'][i] for i in range(3)]; c['yaw']=math.atan2(d[0],d[2]); c['pit']=math.atan2(d[1],math.hypot(d[0],d[2])); return c
CYT=[173+0*i for i in range(94)]
import pickle as _p
try: CYT=_p.load(open('/srv/st/cyt.p','rb'))
except Exception: pass
def mid(q): return (q['x'],q['y']+CYT[int(q['at'])%94],q['z'])
def ang(c,p):
    d=[p[i]-c['eye'][i] for i in range(3)]; h=math.hypot(d[0],d[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],h),math.sqrt(h*h+d[1]**2)
def star(e,beh): 
    for q in pokes(e,(120,)):
        if q['beh']==beh: return q
def stick(c,y,p,g=1.):
    ex=-wr(y-c['yaw'])/.0003125*g; ey=(p-c['pit'])/.0001875*g
    f=lambda v:0 if abs(v)<4 else int(max(-78,min(78,math.copysign(max(8,abs(v)),v)))); return f(ex),f(ey)
def shoot(e,beh,tmax=600,wait=30,extra='',log=None):
    """zoom, track star beh, press A every 12 steps from 'wait' until it reacts"""
    q=star(e,beh); 
    if not q: return None
    n=0; s0=q['pf']; o=q['o']; last=-99; g=None
    while n<tmax:
        c=st(e); q=star(e,beh)
        if not q: return None
        y,p,d=ang(c,mid(q)); x,yy=stick(c,y,p); b='Z '+extra; T=c['T']
        an=wr(q['yaw']-c['yaw']); ok=abs(math.cos(an))>.55 and abs(wr(y-c['yaw']))<.02+30/d and abs(p-c['pit'])<.02+30/d
        if n>=wait and ok and n-last>12 and T>=TMIN: b+=' A'; last=n
        e.step(b.strip(),x,yy); n+=1
        if log is not None: log.append((c,pokes(e,(120,)),e.rf(0x802D2828)))
        if n-last==3 and last>0 and e.w(q['u']+0x94)!=q['st'] or q['st'] in ORB: return T,d,c['p'],c['blk']
        if n-last in (4,6) and star(e,beh) and star(e,beh)['anim']==0x8013dd40: return T,d,c['p'],c['blk']
    return False
ORB=()
TMIN=int(__import__('os').environ.get('TMIN','0'))
