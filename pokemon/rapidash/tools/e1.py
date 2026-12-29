from drv import *
d=D('e1'+sys.argv[1],'S0',secs=100); P2=0x8d30
for ka,ys,xs in eval(sys.argv[2]):
    d.load('S0'); 
    while d.k<ka: d.step('',xs,ys)
    C=d.contacts(d.pred())[:2]
    for i in range(2): d.step('A',0,0)
    while d.k<75: d.step('R')
    e=[v for v in d.ev if v[1]==P2 and v[2]=='3810']+[v for v in d.ev if v[1]==0x8d30 and v[2]=='3810']; print(ka,ys,xs,[(int(a),b.astype(int).tolist()) for a,b in C],e[:1],flush=True)
d.e.close()
