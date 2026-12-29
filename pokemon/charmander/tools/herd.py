from thr import *
import sys
EG=[(-6525,298,1184,102)]
class H(Pl):
    egg=True
    def ch(s): return [q for q in pokes(s.e,(4,)) if not q['fl']&1 and q['beh']!=5]
    def T(s): return s.e.w(0x80040CF4)
    def throw(s,tx,tz,ball=0,log=True,avoid=()):
        e=s.e; E=cart(e)['eye']; S=(EG if s.egg else [])+list(avoid); so=solve(E,tx,tz,S=S,ball=ball); so=[q for q in so if q[0]<25] or so
        if not so: print('no arc to',tx,tz); return None
        so.sort(key=lambda q:q[3]+abs(wr(q[1]-aim(e)[1]))*60); m,y,p,r=so[0]; s.turn(y,p); a=aim(e)
        while s.T()-getattr(s,'lt',0)<47: s.step()
        old={q['o'] for q in items(e)}; s.lt=s.T(); s.step('B' if ball else 'A'); r,o,h,f=fly(E,vel(E,a[1],a[2]),ball,S)
        if log: print('  T%d throw %s at (%d,%d) pred rest (%d,%d) in %d'%(s.T(),'ball' if ball else 'apple',tx,tz,o[0],o[2],r),flush=True)
        return o,s.T()+r
    def wait(s,n):
        for _ in range(n): s.step()
    def show(s):
        N={'77600':'idle','78070':'howl','75ae0':'walk','76030':'run','79210':'shake','79780':'fall','77bc0':'lie','786f0':'hit','79ed0':'JUMP','76500':'roar'}
        print(' T%d'%s.T(),' '.join('%d:(%d,%d)%s%.0f'%(q['beh'],q['x'],q['z'],N.get(hex(q['anim'])[-5:],'?'),q['at']) for q in s.ch()),'| apples',[(round(q['p'][0]),round(q['p'][2])) for q in items(s.e)],flush=True)
