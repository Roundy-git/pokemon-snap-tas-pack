# pert.py k : would another starting arrangement of the two lured ones help? (made up starts, only a test)
from rl2 import *
import glob
ks=eval(sys.argv[1]); w0=ldw('w_N2.p'); w0.nrand=0
g_=lambda n,t=C.c_int:t.in_dll(AL,n); g_('QMAX',C.c_float).value=3.4; g_('QMIN',C.c_float).value=3.05; g_('DOWN').value=1; g_('APPLE').value=1
S=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('/srv/v/pool/ED_057*'))[-2:]]
v=w0.v; b0=math.atan2(v[2].x-v[0].x,v[2].z-v[0].z)
for k in ks:
    w=cpw(w0); th,dx=k; w.v[2].x=w.v[0].x+103*math.sin(b0+math.radians(th)); w.v[2].z=w.v[0].z+103*math.cos(b0+math.radians(th)); w.v[0].x+=0; w.v[1].x+=dx*math.sin(w.v[1].yaw); w.v[1].z+=dx*math.cos(w.v[1].yaw)
    on(True); B=(0,)
    for s,T in ((0,250),(1,120)):
        a=S[s%len(S)][1]; r=anneal(w,len(a),a,13,abs(hash(k))%9999+s,T); q_=judge(w,r,(-2,0,2))
        if q_[0]>B[0]: B=(q_[0],r[1],q_[1],q_[3])
        if B[0] and s: r=anneal(w,len(B[1]),B[1],10,77,30); q_=judge(w,r,(-2,0,2)); B=max(B,(q_[0],r[1]),key=lambda x:x[0])
    print('turn',th,'V2 shift',dx,'->',B[0],B[3][B[3].index('main'):] if len(B)>3 else '',flush=True)
