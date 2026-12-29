from ph1 import *
SP={0x140:0}
class R(Biz):
    """ride helper: per step state, spawn times"""
    def st(s):
        b=s.w(0x80366BAC); bi=s.w(b); q=s.rf(0x80366BA4); return dict(T=s.w(0x80040CF4),b=bi,p=q,z=s.rf(0x80366BB8)-(6000 if bi==3 else 0),x=s.rf(0x80366BB0),y=s.rf(0x80366BB4))
    def zub(s):
        r={}
        for z in pokes(s):
            if z['beh'] in(4,5): 
                if z['u'] not in KEY: KEY[z['u']]='HL' if z['beh']==5 else ('HR' if z['y']>2000 else 'LOW')
                r[KEY[z['u']]]=z
        return r
    def go(s,b='',n=1,x=0,y=0,sp=None):
        """step n, noting spawns in s.sp"""
        for i in range(n):
            s.step(b,x,y)
            if s.watch:
                for k,z in s.zub().items():
                    if not z['fl'] and k not in s.sp: s.sp[k]=(s.w(0x80040CF4),s.w(0x80040CF8),round(z['at']))
KEY={}
def start(tag,state,secs=900):
    e=R(tag,secs=secs); e.tg=tag; e.watch=False; e.sp={}; e.step(); lo(e,state); return e
def lo(e,state): e.load('/srv/bz/w/%s.State'%state); e.log=[]; e.sp={}
