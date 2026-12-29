from lib import *; import random
k=int(sys.argv[1]);e=open_('c7%d'%k); t0=time.time()
F=lambda s:(s*214013+2531011)&0xffffffff
def adv(s,s2):
    n=0
    while s!=s2 and n<300: s=F(s); n+=1
    return n
tt,x,y=[(1346,0,60),(1346,0,70),(1346,20,70)][k]
e.load(W+'R1.State'); L=[]
def st(*a): e.step(*a); L.append(a)
while T(e)<1388:
    t=T(e)
    if t>=tt and not any('B' in a[0] for a in L): st('B',x,y)
    elif t in (tt-2,tt-1): st('',x,y)
    else: st('')
nm='Q%d'%k; e.save(W+nm+'.State'); s0=e.w(0x80040F40); print(k,'n',len(L),'T',T(e),'seed %08x'%s0,flush=True); pickle.dump((L,s0),open(nm+'.p','wb'))
j=0
while time.time()-t0<80:
    j+=1; r=''; e.load(W+nm+'.State'); s=s0
    for i in range(4*j+100*k): s=F(s)
    print(e.ev("memory.write_u32_be(0x40F40,%d,'RDRAM')"%s)) if j<3 else e.ev("memory.write_u32_be(0x40F40,%d,'RDRAM')"%s); e.c={}
    out=[]; prev={}; Y=[]; land=None; aa=None
    while T(e)<1401:
        e.step(''); s2=e.w(0x80040F40); out.append((T(e),adv(s,s2))); m=mons(e)
        it=items(e); q=it[-1]['p'] if it else None
        if q and q[1]<=12.1 and not land: land=(T(e),[round(v) for v in q],items(e)[-1]['rest'])
        if not 0 in m and T(e)>1395: break
        for b in (0,4,5):
            if b in m:
                yy=m[b]['yaw']
                if b in prev and prev[b]!=yy or (b==0 and b not in prev):
                    d=round(yy/math.pi*180)%360; z=s; h=[]
                    for i in range(out[-1][1]):
                        z=F(z)
                        if (z>>16)*360//65536==d: h.append(i+1)
                    Y.append((T(e),b,d,h,AN.get(m[b]['anim'])))
                prev[b]=yy
        s=s2
    if 0 in m: 
        z=s0
        print(k,j,'land',land,'M',[round(m[0][c],2) for c in ('x','z','at')],AN.get(m[0]['anim']),Y,[o for o in out if o[1]],'T',T(e),flush=True)
print(k,j); e.close()
