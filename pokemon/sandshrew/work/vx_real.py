# play a list of actions in the game: real.py STATE actsfile OUT [n of actions]
from lure import *
BN={0x10:'R',0x8000:'A',0x4000:'B',0:''}
def bn(b): return ' '.join(k for k,v in BT.items() if b&v and v)
def play(g,acts,W_=None,pr=1,log=None):
    """W_ = simulated world going along. each act: c,n,x,y,k,r"""
    def s(b,x,y):
        n=g.step(bn(b),x,y)
        while n==0: n=g.step(bn(b&0x10),x,y) if 0 else g.step(bn(b),x,y)
        if W_ is not None:
            for _ in range(n): wstep(W_,b,x,y)
        if log is not None: log.append(dict(n=len(g.inp),T=g.T(),mons=g.mons(),items=g.items(),z=bytes(g.z),eb=g.last,w=None if W_ is None else [(v.x,v.z,v.st) for v in W_.v]))
    for a in acts:
        c,n,x,y,k,r=a; h=0x10 if r else 0
        if CB[c]:
            s(h|CB[c],0,0)
            for _ in range(15): s(h,0,0)
        for _ in range(n): s(h,x,y)
        if k: s(h|k,x,y); s(h,0,0)
        if pr:
            o=OFFW[g.z.blk]; print(a,'q %.3f'%(g.z.blk+g.z.m),'game',[(round(m['x']),round(m['z']),ANN[m['an']]) for m in g.mons()],'sim',[(round(v.x+o[0]),round(v.z+o[1]),SN[v.st]) for v in W_.v if v.st>=0] if W_ is not None else '','err',round(g.last,3),flush=True)
def cap(g,n): g.save(n); pickle.dump((bytes(g.z),g.mons(),g.items(),g.up),open('w_%s.p'%n,'wb'))
if __name__=='__main__':
    s,f,o=sys.argv[1:4]; B=pickle.load(open(f,'rb')); acts=B[int(sys.argv[5]) if len(sys.argv)>5 else 0][1]; N=int(sys.argv[4]) if len(sys.argv)>4 else 99
    g=G('r'+o); g.load(s); L=[]; play(g,acts[:N],ldw('w_%s.p'%s),log=L); cap(g,o); pickle.dump(L,open(o+'.log','wb')); print('err',g.err,len(g.inp)); g.e.close()
