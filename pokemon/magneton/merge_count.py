import sys,time; from lib import *
w=int(sys.argv[1]); T0=time.time(); e=Biz('m%d'%w)
B=['c2','j23','j23_1.57_98_113','j23x_128','kf1_17983165217']
V=[('',0,0,0),('R',0,0,0),('',60,0,0),('',-60,0,0),('B',0,0,0),('B',50,0,0),('B',-50,0,0),('A',0,0,0),('Z',0,0,0)]
J=[(b,v) for v in V for b in B[::-1]][w::3]
for b,v in J:
    if time.time()-T0>480: print('time',flush=True); break
    e.load('/tmp/t/%s.State'%b); last=None; mx=0; ev=[]
    for n in range(520):
        bt=v[0]
        if bt in('A','B') and n%46>1: bt=''
        e.step(bt,v[1] if n<40 else 0,0)
        if n%2: continue
        p=poks(e,(81,82)); c=(sum(q[0]==81 for q in p),sum(q[0]==82 for q in p)); mx=max(mx,c[1])
        if c!=last:
            s=st(e); d=[round(math.dist(s['eye'],q[1])) for q in p]; ev.append((n,c,d)); last=c
    print(b,v,'max Magneton',mx,ev,flush=True)
e.close()
