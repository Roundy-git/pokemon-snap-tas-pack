from L import *
import os
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def view(e): c=cart(e); E,A=c['eye'],c['at']; return E,math.atan2(A[0]-E[0],A[2]-E[2]),math.asin(max(-1,min(1,(A[1]-E[1])/math.dist(A,E))))
def aim(e):
    O=off(e); t=[e.rf(0x80382C1C+4*i)+O[i] for i in range(3)]; E=cart(e)['eye']; d=[t[i]-E[i] for i in range(3)]; return E,math.atan2(d[0],d[2]),math.asin(d[1]/math.sqrt(sum(x*x for x in d)))
class G:
    def __init__(s,tag,secs=600): s.e=Biz('G'+tag,secs=secs); s.e.step(); s.inp=[]; s.par=None; s.tag=tag
    def load(s,n): s.e.load('/srv/st/%s.State'%n); s.e.c={}; s.inp=[]; s.par=n; s.ev={}
    def save(s,n): s.e.save('/srv/st/%s.State'%n); pickle.dump((s.inp,s.par,dict(s.ev)),open('/tmp/cl/st/%s.p'%n,'wb'))
    def step(s,b='',x=0,y=0): s.e.step(b,int(round(x)),int(round(y))); s.inp.append((b,int(round(x)),int(round(y))))
    @property
    def T(s): return s.e.w(0x80040CF4)
    def q(s): c=cart(s.e); return c['blk']+c['p'],c['lat']
    def mons(s): return pokes(s.e,(90,91))
    def watch(s):
        """record spawns"""
        for m in s.mons():
            if m['o'] not in [v[2] for v in s.ev.values()]:
                k={(2742,2066):1,(2985,2507):2,(3588,2689):3,(5730,4000):4}; p=min(k,key=lambda a:math.hypot(a[0]-m['x'],a[1]-m['z']))
                if math.hypot(p[0]-m['x'],p[1]-m['z'])<8 and m['y']<-150: s.ev.setdefault(k[p],(s.T,m['id'],m['o'],round(s.q()[0],4),round(s.q()[1],3)))
os.makedirs('/tmp/cl/st',exist_ok=True)
