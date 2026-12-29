from lib import *
e=open_('s6'); e.load(W+'L2_24_11_60_25.State'); L=[]
def st(*a): e.step(*a); L.append(a)
t0=time.time(); phase=0; nxt=700; last={}
while T(e)<1330 and time.time()-t0<100:
    t=T(e); c=cart(e)
    b=''
    if phase==0 and t>=700: b='C_Left'; phase=1; tc=t
    elif phase==1 and t>=tc+22: b='C_Left'; phase=2; tc=t
    elif phase==2 and c['lat']<.47: b='C_Right'; phase=3; tc=t
    st(b)
    if t>=nxt: print(desc(e)[:330]); nxt=t+45
e.save(W+'R1.State'); pickle.dump(L,open('R1.p','wb')); print(desc(e)); e.close()
