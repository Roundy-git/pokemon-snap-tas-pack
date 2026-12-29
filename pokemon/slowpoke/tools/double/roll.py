from snipe import *
src,j,E,CH=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]) # E: save at, CH: check
tag='rl%d'%j
b=SB(tag,src+'.State',secs=560); L=pickle.load(open(src+'.pk','rb')); b.load(src+'.State',L['log']); s=b.st(); t0=time.time(); n=0
def turn(bt=None,at=2):
    global n
    b.press('C_Right' if n%2 else 'C_Left',2)
    if bt: b.wait(at); b.press(bt,2); b.wait(13-at)
    else: b.wait(15)
    n+=1; return b.st()
while s['T']<E: s=turn()
b.save(tag+'_b'); L0=list(b.e.log); n0=n
V=[(None,0,0)]+[(x,tn,at) for tn in range(0,4) for x in('B','A') for at in(1,5,9)]
for x,tn,at in V[j::4]:
    b.load(tag+'_b.State',L0); n=n0; s=b.st(); i=0
    while s['T']<CH: s=turn(x if i==tn else None,at); i+=1
    p=b.slow(s,(5836.,-4477.)); q=b.slow(s,(5498.,-2010.))
    print(x,tn,at,'T',s['T'],hex(p['k'])[-5:],round(p['t'],1),'S2',q and (hex(q['k'])[-5:],round(q['t'],1)),flush=True)
b.e.close()
