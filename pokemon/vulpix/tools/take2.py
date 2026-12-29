# take2.py state zfile tag : like take.py, but every step gets exactly the planned input (goes back and shifts a press by a frame when the game read it late)
from take import *
def close(a,b): return abs(a.pitch-b.pitch)<2e-4 and abs(a.ax-b.ax)<2e-4 and abs(a.ay-b.ay)<2e-4 and abs(a.yaw-b.yaw)<2e-4 and a.thr==b.thr and a.zoom==b.zoom and max(abs(p-q_) for p,q_ in zip(a.eye,b.eye))<.05 and max(abs(p-q_) for p,q_ in zip(a.at,b.at))<.01
def ioff(g,ZE,k,j):
    # offset in steps of the item thrown at step j, game against simulator; None = not there
    of=OFFW[g.z.blk]; I=[(t['p'][0]-of[0],t['p'][1],t['p'][2]-of[1]) for t in g.items() if t['st'] in (1,2)]
    new=max(ZE[j+1].id[x] for x in range(8))
    for dk in (0,-1,1,-2,2):
        z=ZE[min(k+dk,len(ZE)-1)]
        for x in range(8):
            if z.id[x]==new and z.it[x].state>0 and any(sum(abs(p[c]-z.it[x].pos[c]) for c in range(3))<4 for p in I): return dk
    return None
def feed(g,w,L,tag,secs=100,pr=1):
    """returns list of simulator worlds' last state, number of steps done, notes"""
    ZE=[cpw(w)]; 
    for u in L: z=cpw(ZE[-1]); wstep(z,*u); ZE.append(z)
    i=0; sn=[]; t0=time.time(); note=[]; alt={}; N=len(L); fr=0; ins=[]; pn=0; OF={}
    nxt=lambda i:L[i] if i<N else (0x2000,0,0)
    while i<N and time.time()-t0<secs:
        c=[nxt(i)]
        for k in (1,2):
            if nxt(i+k)!=c[0] : c.append(nxt(i+k)); break
        if i and L[i-1]!=c[0]: c.append(L[i-1])
        c=list(dict.fromkeys(c)); a=alt.get(fr,0)
        if len(c)>1 or a: 
            p='/tmp/tk_%s_%d.State'%(tag,fr%12); g.e.save(p); sn.append((fr,i,p,len(g.inp),cpy(g.z),g.up,len(c))); sn=sn[-12:]
        if a>=len(c): ok=False
        else:
            u=c[a]; pool=g.up; n=g.step(bn(u[0]),u[1],u[2]); ok=True
            i2=i+n
            if n>2 or n>1 and pn: ok=False
            elif i2<=N and g.last<.02 or i2>N: 
                ok=i2<=N and close(g.z,ZE[i2].c)
                if not ok:
                    for h in g.H:
                        k=i2+h.t-g.z.t
                        if i<=k<=N and k-i<=2 and close(h,ZE[k].c): g.z=h; g.Hz=h; n=k-i; i2=k; ok=not(n>1 and pn); break
            elif g.last>=.02: note.append((i,'half',round(g.last,2)))
            if ok and n==1:
                for j in (i2-3,i2-4,i2-5,i2-6,i2-7,i2-8):
                    if 0<=j<N and L[j][0]&0xC000 and not L[j][0]&0x2000: OF.setdefault(j,{})[i2]=ioff(g,ZE,i2,j)
                j=max([x for x in OF if x>=N-9],default=-1) if i2==N else i2-8
                if 0<=j<N and j in OF and len(OF[j])>2:
                    q=[OF[j][a] for a in OF[j] if a>=min(j+4,N-2)]
                    if q.count(0)*2<len(q):
                        note.append((j,'throw',q)); ok=False
                        while len(sn)>1 and sn[-1][1]>j+1: sn.pop()
            if ok: i=i2; fr+=1; pn=n; continue
        # back
        while sn:
            f_,i_,p,li,z_,up,nc=sn.pop(); al=alt.get(f_,0)+1
            for k in [k for k in alt if k>f_]: del alt[k]
            if al<nc: alt[f_]=al; break
        else: return ZE,i,note+['stuck at %d'%i]
        g.e.load(p); g.e.c={}; del g.inp[li:]; g.z=cpy(z_); g.up=up; g.up2=up; fr=f_; i=i_; pn=0; note.append(('back',i_,al))
    return ZE,i,note
def dev(g,z):
    of=OFFW[g.z.blk]; return [(round(m['x']-v.x-of[0],1),round(m['z']-v.z-of[1],1),round((m['yaw']-v.yaw+math.pi)%(2*math.pi)-math.pi,2),ANN[m['an']],round(m['at'],1),SN[v.st],round(v.at,1)) for m,v in zip(g.mons(),z.v)]
if __name__=='__main__':
    st_,f,tag=sys.argv[1:4]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); w.nrand=0; L,zs=lst(w,d['acts'],d['S']); g=G('t'+tag); g.load(st_); t0=time.time(); ZE,i,note=feed(g,w,L,tag); D=dev(g,ZE[i]); print('steps',i,'of',len(L),'t',round(time.time()-t0),'backs',len([x for x in note if x[0]=='back']),note[-3:],D)
    pre=len(g.inp)
    for _ in range(8): g.step('Z')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); inp=list(g.inp); g.e.close(); r=prun([b],n=1)[0]; print(tag,'plan',d['v'],'GAME',r['score'],'same',r['same'],r['clr'][:4],r['tot'][:4]); pickle.dump(dict(b=b,inp=inp,sc=r,st=st_,plan=d,pre=pre),open('ph_%s.p'%tag,'wb'))
