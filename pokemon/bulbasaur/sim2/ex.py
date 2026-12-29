from sr import *; from pa import compose,best_aim,fast,at_of,setcells,RD
setcells(sorted({(int(round(q[0]/200)*200),100,int(round(q[2]/200)*200)) for q in RD[(RD[:,3]>.02)&(RD[:,3]<.7)]}))
def plan(n,r):
    w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; return steps(w,r[1],r[2],r[3])
def exact(z,seeds=None):
    if z.c.blk!=1: return 0,None,None,None
    M=[dict(id=1,anim=v.an,time=float(int(v.at)),pose=99 if v.an==9 else 0,pos=(v.x,v.y,v.z),yaw=v.yaw%6.283185) for v in z.v]; e=tuple(z.c.eye); geo(z)
    y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; sc,m=compose('river',1,M,e); b=best_aim(sc,m,e,seeds=seeds or [(y,p)],top=1); q=fast(sc,e,at_of(e,b[1],b[2]),m); return b[0],q,(b[1],b[2]),M
def desc(f):
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); L,z=plan(n,r); q=exact(z)
    return q[0],round(r[0]),f,'m%.3f nr%d'%(z.c.m,z.nrand),(q[1].size,q[1].same,list(q[1].clr)[:3],list(q[1].tot)[:3]) if q[1] else '',[(v.an,round(v.at),round(math.hypot(v.x-z.c.eye[0],v.z-z.c.eye[2]))) for v in z.v],len(L),''.join('B' if a[4]==0x4000 else 'a' for a in r[1])
if __name__=='__main__':
    F_=sorted(glob.glob(sys.argv[1]))[:int(sys.argv[2])]
    with mp.Pool(4) as p:
        for x in sorted(p.imap(desc,F_),key=lambda q:-q[0]): print(*x)
