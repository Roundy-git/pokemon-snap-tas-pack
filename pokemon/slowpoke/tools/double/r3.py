from lib import *
e=Biz('r3',secs=60); e.step(); e.load('/srv/bz/w/r1R_800.State'); e.step(); adv(e,40)
s=st(e); print(s); f=lambda v:struct.unpack('>f',struct.pack('>I',v))[0]
for p in pokes(e,(79,)): print(p['P'],p['Y'],'radius',f(p['ud'][20]),[round(f(v)+w) for v,w in zip(p['ud'][7:10],s['W'])],[round(a+b) for a,b in zip(p['P'],s['W'])],hex(p['ud'][32]))
e.shot('/srv/bz/w/r3.png'); e.close()
