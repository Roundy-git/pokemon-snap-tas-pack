import sys,time; from lib import *
w=int(sys.argv[1]); T0=time.time(); e=Biz('p%d'%w)
for t in range(1+2*w,60,6):
    if time.time()-T0>400: print('time',t); break
    e.load('/tmp/t/kf1_17983165217.State'); mx=0; m3=0; pz=0
    for n in range(t+190):
        b='Start' if t<=n<t+2 else 'B' if t+45<=n<t+47 else ''
        e.step(b)
        if e.w(0x80040CF4)==0: pass
        if (n-t)%2==0 or n>t+66:
            p=poks(e,(81,82)); mx=max(mx,sum(q[0]==82 for q in p)); m3=max(m3,sum(q[0]==81 for q in p))
            if n==t+40: a=str(p)
            if n==t+42: pz=a==str(p)
    p=poks(e,(81,82)); print(t,'paused' if pz else 'NOPAUSE','maxMagneton',mx,'maxMagnemite',m3,'end',sorted(q[0] for q in p),flush=True)
e.close()
