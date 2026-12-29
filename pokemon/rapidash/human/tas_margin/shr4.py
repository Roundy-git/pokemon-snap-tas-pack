# best photo per try, only aims where the cursor is NOT locked on the middle Rapidash (aim line 50+ units to its left)
from amap import *
P=(-.045,-.025,-.005); clr=lambda b: bytes([b[0],b[1]&~0x20])+b[2:]
def mbear(b,N):
    E=struct.unpack('>3f',b[8:20]); l=struct.unpack('>I5f',b[0x20+24*N.index('M'):0x38+24*N.index('M')]); dx,dz=l[2]-E[0],l[4]-E[2]; return math.atan2(dx,dz),math.hypot(dx,dz)
def lfirst(b,N): L=[b[0x20+24*k:0x38+24*k] for k in range(3)]; o=sorted(range(3),key=lambda k:'MLR'.index(N[k])); return b[:0x20]+b''.join(L[k] for k in o)+b[0x68:]
def ev_(W,quiet=False):
    J=[];Q=[];out=[]
    for i,(v,ks,ev,s,R) in enumerate(W):
        for k,_,b in R:
            ya,pi,N=lab(b)
            if len(N)!=3: continue
            mb,dm=mbear(b,N); y0=mb+math.asin(min(1,52/dm)); b2=lfirst(clr(b),N)
            for p in P:
                for j in range(6): J.append(reaim(b2,y0+.01*j,p)); Q.append((i,k,p,j))
    S={q:o['score'] for q,o in zip(Q,prun(J,n=4))}
    for i,(v,ks,ev,s,R) in enumerate(W):
        q=[a for a in S if a[0]==i]; st={}
        for e in ev:
            if e[2]=='3810' and (e[0]<100 or e[0]>235): st.setdefault({0x6030:'p1',0x8d30:'p2',0xba30:'p3'}.get(e[1]&0xfffff),[]).append(e[0])
        nm=' '.join(('%s%+d'%z if z[1] else z[0]) for z in v.items()) or 'TAS'
        if not q: print('%-46s LOST'%nm); out.append(0); continue
        bk={k:max(S[a] for a in q if a[1]==k) for k in sorted({a[1] for a in q})}; saf=max(min(S[(i,k,p,j+h)] for h in range(3)) for k in bk for p in P for j in range(4))
        print('%-46s mid %d right %d left %d R p%.4f | best %d | +-.01 aim %d |'%(nm,(st.get('p1') or [0])[0],(st.get('p3') or [0])[0],(st.get('p2') or [0])[-1],s['p'],max(bk.values()),saf),bk,flush=True); out.append(max(bk.values()))
    return out
if __name__=='__main__':
    W=[w for t in sys.argv[1:] for w in pickle.load(open('shm_%s.p'%t,'rb'))]; o=np.array(ev_(W)); print('tries',len(o),'lost',sum(o==0),'usual',np.median(o),'>=5680:',sum(o>=5680),'>=5650:',sum(o>=5650))
