# replay the finished inputs with another seed. args: out  when  seeds(hex)...
import sys,time,pickle,struct,math; sys.path[:0]=['/srv/bz','/tmp/w/emu']
from bzemu import *; from c2 import snap
import tr
out,when=sys.argv[1],int(sys.argv[2]); R=[]
for sd in sys.argv[3:]:
    b=Bz(170,movie='/srv/bz/w/auth.bk2',nomovie=False,passive=True,every=True); T=[]; last=None; sl=[]; ph=None; r0=None
    try:
        while True:
            f=b.wait()
            if f<=1: b.cmd('I 1')
            q=b.w(0x80040F40)
            if f==when: r0=q; 
            if f==when and sd!='same': b.cmd(f'W {0x40F40} {int(sd,16)}'); b.pg={}; q=b.w(0x80040F40)
            sl.append(q)
            d=b.w(0x80040CF8)
            if f>=1200 and d!=last and f%2==0 or f in(1300,1377,1510,1817,1992,2054):
                last=d; b.f=f; S=snap(b); T.append((f,b.step,S['eye'],S['at'],[(p['id'],p['P'],p['Y'],round(p['t'],2),p['ud'][32]) for p in S['p'] if p['P'] and p['id'] in(52,143)]))
            if f==2075: ph=b.rd(0x800B0598,0x3a0); break
            b.go(0)
    except EOFError: print('eof',f)
    b.close(); R.append(dict(seed=sd,was=r0,T=T,sl=sl,ph=ph)); pickle.dump(R,open(f'/tmp/bk/seed_{out}.p','wb')); print(sd,hex(r0 or 0),'rng changes',sum(a!=c for a,c in zip(sl,sl[1:])),flush=True)
