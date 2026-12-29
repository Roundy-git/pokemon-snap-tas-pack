from lib import *
k=int(sys.argv[1]); lim=[.44,.41,.38][k]
e=open_('s7%d'%k); e.load(W+'L2_24_11_60_25.State'); L=[]
def st(*a): e.step(*a); L.append(a)
phase=0; sv=0; tag=int(lim*100)
while T(e)<1330:
    t=T(e); b=''
    if phase==0 and t>=700: b='C_Left'; phase=1; tc=t
    elif phase==1 and t>=tc+22: b='C_Left'; phase=2; tc=t
    elif phase==2 and cart(e)['lat']<lim+.01: b='C_Right'; phase=3; tc=t
    st(b)
    if t>=1280 and not sv: sv=1; e.save(W+'R0_%d.State'%tag); pickle.dump(L,open('R0_%d.p'%tag,'wb'))
e.save(W+'R1_%d.State'%tag); pickle.dump(L,open('R1_%d.p'%tag,'wb')); print(tag,desc(e)); e.close()
