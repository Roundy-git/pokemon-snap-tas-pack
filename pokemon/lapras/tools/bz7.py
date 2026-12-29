# end of course, look at menus. replay chosen final from p3.State
from ride import *
Z=pickle.load(open('/srv/lp/%s.p'%sys.argv[1],'rb')); z=Z[int(sys.argv[2])]; W='/srv/bz/w/'
e=Biz('r7',secs=600); e.step(); e.load(W+'p3.State'); e.log=[]
for b,x,y in z[2]: e.step(b,x,y)
print(e.rd(0x800B0598+0x3a0*2,0x3a0)==z[1],flush=True); n=0
def tap(b,w=60,x=0,y=0,d=3):
    global n
    for _ in range(d): e.step(b,x,y)
    for _ in range(w): e.step()
    e.shot(W+'e7_%02d.png'%n); n+=1
tap('Start',50); tap('',26,0,-90,4); tap('A',120)
for q in (sys.argv[3] if len(sys.argv)>3 else 'AAAAAA'): tap({'A':'A','B':'B','.':''}.get(q,''),70,90 if q=='r' else 0,-90 if q=='d' else 90 if q=='u' else 0,4)
e.save(W+'end7.State'); pickle.dump(e.log,open('/srv/lp/end7.p','wb')); e.close()
