# python3 tree.py src out j Tsave Tcheck wantkey tmin tmax Tout
from snipe import *
src,out,j,TS,TC,want,TO=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],int(sys.argv[7])
tag='tr%d%s'%(j,os.environ.get('W','')); b=SB(tag,src+'.State',secs=400); L=pickle.load(open(src+'.pk','rb')); b.load(src+'.State',L['log']); s=b.st(); n=int(L.get('par',0)); print('yaw',s['yaw'],s['m']); b.wait(int(os.environ['W']))
def turn(bt=None,at=2):
    global n
    b.press('C_Right' if n%2 else 'C_Left',2)
    if bt: b.wait(at); b.press(bt,2); b.wait(13-at)
    else: b.wait(15)
    n+=1; return b.st()
while s['T']<TS: s=turn()
b.save(tag+'_b'); L0=list(b.e.log); n0=n
V=[(None,0,0)]+[('B',tn,at) for tn in (0,1,2) for at in range(1,12,2)]
for x,tn,at in V[j::4]:
    if os.path.exists('/srv/bz/w/%s.State'%out): break
    b.load(tag+'_b.State',L0); n=n0; s=b.st(); i=0; sv=0
    while s['T']<TC:
        s=turn(x if i==tn else None,at); i+=1
        if s['T']>=TO and not sv and i>tn: b.save(tag+'_o'); sv=(list(b.e.log),n%2,s['T'],s['m'])
    p=b.slow(s,(5836.,-4477.)); q=b.slow(s,(5498.,-2010.)); ok=hex(p['k'])[-5:]==want
    print(x,tn,at,'T',s['T'],hex(p['k'])[-5:],round(p['t'],1),'S2',q and (hex(q['k'])[-5:],round(q['t'],1)),sv[1:],ok,flush=True)
    if ok: os.system('mv /srv/bz/w/%s_o.State /srv/bz/w/%s.State'%(tag,out)); pickle.dump(dict(log=sv[0],par=sv[1]),open(out+'.pk','wb')); break
b.e.close()
