import sys,pickle; sys.path[:0]=['/srv/bz','/tmp/w/emu','/srv/lp']
from biz import *; from idx import walk
e=Biz('m1',secs=900); M=0x80366BA4; X=[1,0]
def ls(): return e.w(0x80040CF4)
def idx():
    s=e.w(0x80040F40)
    if s!=X[0]: X[1]+=walk(X[0],s); X[0]=s
    return X[1]
def st(b='',n=1,x=0,y=0):
    for _ in range(n): e.step(b,x,y); idx()
def tap(b,w,n=3): st(b,n); st('',w)
def dn(k): 
    for _ in range(abs(k)): st('',4,0,-90 if k>0 else 90); st('',24)
def wait(lo,mx=3000):
    n=0
    while ls()>150 and n<mx: st(); n+=1
    while ls()<lo and n<mx: st(); n+=1
    if n>=mx: e.shot('/srv/bz/w/fail.png'); print('timeout',ls(),idx()); sys.exit(1)
def go(c): dn(c); tap('A',30); tap('A',0)
def retry(): tap('Start',50); dn(2); print('retry at idx',idx(),'ls',ls()); tap('A',0)
def quit(): tap('Start',50); dn(1); print('quit at idx',idx(),'ls',ls()); tap('A',200); [tap('A',60) for _ in range(3)]
st('',5); print('seed',e.w(0x80040F40),flush=True)
go(3); wait(340); retry(); wait(340); quit(); e.shot('/srv/bz/w/a1.png'); print('lab',flush=True)
go(-2); wait(400); 
for w in (500,420,700): retry(); wait(w)
quit(); e.shot('/srv/bz/w/a2.png'); go(-1); wait(306); print('beach idx',idx(),ls(),e.n,flush=True); e.shot('/srv/bz/w/a3.png')
e.save('/srv/bz/w/beach857.State'); pickle.dump((e.log,X),open('/srv/lp/menu.p','wb')); e.close()
