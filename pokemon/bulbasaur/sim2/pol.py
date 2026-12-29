from pa import *
R=pickle.load(open(sys.argv[1],'rb')); R.sort(key=lambda r:-r[0]); n=R[0][5][0]
def pp(r):
    s=Ps.from_buffer_copy(r[3]); E=EE(*r[4]); t,q,M,eye,sc,m=full(s,E,n); b=best_aim(sc,m,eye,seeds=[(s.yaw,s.pit)],top=1); q=fast(sc,eye,at_of(eye,b[1],b[2]),m)
    return r[0],t,b[0],q.idx,q.size,q.same,list(q.clr)[:n],list(q.tot)[:n],[(x['anim'],x['time'],tuple(round(v) for v in x['pos'])) for x in M]
if __name__=='__main__':
    with mp.Pool(4) as p:
        for x in p.map(pp,R[:8],1): print(*x)
