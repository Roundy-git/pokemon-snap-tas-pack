# stg.py world resultfile n out : play the first n actions in the game from state, keep the state; compare
from real import *
from an import AL,Act
src,f,n,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; idx=int(sys.argv[5]) if len(sys.argv)>5 else 0
o=pickle.load(open(f,'rb'))[idx]; g=G('s'+out); g.load(src); w=ldw('w_%s.p'%src)
def go(g,a,w):
    c,n,x,y,k,r,wt=a; h=0x10 if r else 0
    def s(b,x,y):
        m=g.step(bn(b),x,y)
        while m==0: m=g.step(bn(b),x,y)
        for _ in range(m): wstep(w,b,x,y)
    for _ in range(wt): s(h,0,0)
    if c:
        s(h|c,0,0)
        for _ in range(15): s(h,0,0)
    while w.c.thr>n: s(h,0,0)
    for _ in range(n): s(h,x,y)
    while w.c.thr>0: s(h,x,y)
    s(h|k,x,y); s(h,0,0); of=OFFW[g.z.blk]
    print(a,'q %.3f'%(g.z.blk+g.z.m),'game',[(round(m['x']),round(m['z']),ANN[m['an']]) for m in g.mons()],'sim',[(round(v.x+of[0]),round(v.z+of[1]),SN[v.st]) for v in w.v if v.st>=0],'err',round(g.last,3),'sync',w.c.t-g.z.t,flush=True)
if __name__=='__main__':
    for a in o[1][:n]: go(g,a,w)
    cap(g,out); g.e.close()
