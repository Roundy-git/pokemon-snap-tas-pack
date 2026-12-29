from lib import *
k=int(sys.argv[1]);e=open_('c9%d'%k); t0=time.time(); V=eval(sys.argv[2])
F=lambda s:(s*214013+2531011)&0xffffffff
def adv(s,s2):
    n=0
    while s!=s2 and n<300: s=F(s); n+=1
    return n
for v in V[k::3]:
    if time.time()-t0>85: print('skip',v); continue
    J,tt,n,x,y,rs,gap=v; Jp=J-44
    e.load(W+'R0.State'); L=[]; D=0; land=None; thr=0
    def st(*a): e.step(*a); L.append(a)
    while T(e)<1401:
        t=T(e); r='R' if (t>=rs and D<Jp and not thr and t<tt-gap) or (thr and t>tt and D<J) else ''; s=e.w(0x80040F40)
        if t>=tt and not thr: thr=1; st((r+' B').strip(),x if n else 0,y if n else 0)
        elif t>=tt-n and not thr: st(r,x,y)
        else: st(r)
        if r: D+=adv(s,e.w(0x80040F40))//4
        if t>tt+38 and not land:
            it=items(e)
            if it and it[-1]['p'][1]<=12.1: land=(T(e),D)
        if t>1396 and 0 not in mons(e): break
    m=mons(e); c=cart(e)
    if 0 in m: print(v,'land',land,AN.get(m[0]['anim']),'at',round(m[0]['at'],2),T(e),[round(m[0][q]) for q in 'xz'],'yaws',[round(m[b]['yaw']*57.2958)%360 for b in (0,4,5)],'p %.4f'%c['p'],flush=True)
    else: print(v,'land',land,'none')
    if 0 in m and AN.get(m[0]['anim'])=='a2': nm='E_%d_%d_%d_%d_%d_%d_%d'%v; e.save(W+nm+'.State'); pickle.dump(L,open(nm+'.p','wb'))
e.close()
