from lib import *
TE=1401; k=int(sys.argv[1]); SF=sys.argv[3];e=open_('c10%d%s%s'%(k,SF,sys.argv[1])); t0=time.time(); V=eval(sys.argv[2])
F=lambda s:(s*214013+2531011)&0xffffffff
def adv(s,s2):
    n=0
    while s!=s2 and n<300: s=F(s); n+=1
    return n
for v in V[k::3]:
    if time.time()-t0>85: print('skip',v); continue
    J,tt,n,x,y,Jp,gap=v[:7]; dl=v[7]   # Jp R steps ending gap before the throw, the rest after
    rs=tt-gap-Jp; e.load(W+('R0' if rs<1332 else 'R1')+SF+'.State'); L=[]; D=0; land=None; thr=0; q=None
    def st(*a): e.step(*a); L.append(a)
    while T(e)<TE:
        t=T(e); s=e.w(0x80040F40); r='R' if (t>=rs and D<Jp and not thr) or (thr and t>tt+dl and D<J) else ''
        if t>=tt and not thr: thr=1; st((r+' B').strip(),x if n else 0,y if n else 0)
        elif t>=tt-n and not thr: st(r,x,y)
        else: st(r)
        if r: D+=adv(s,e.w(0x80040F40))//4
        if t>tt+30 and not land:
            it=items(e); pq=q; q=it[-1]['p'] if it else None
            if q and q[1]<=12.1: land=(T(e),D,round(q[0]),round(q[2]),round(math.asin((A[1]-E[1])/20),3))
        if t==tt+1 or t==tt: c=cart(e); A,E=c['at'],c['eye']
        if t>1396 and 0 not in mons(e): break
    m=mons(e); c=cart(e)
    if 0 in m: print(v,'land',land,AN.get(m[0]['anim']),'at',round(m[0]['at'],2),T(e),[round(m[0][q]) for q in 'xz'],'yaws',[round(m[b]['yaw']*57.2958)%360 for b in (0,4,5)],'p %.4f'%c['p'],flush=True)
    else: print(v,'land',land,'none',flush=True)
    if 0 in m and AN.get(m[0]['anim'])=='a2': nm='E'+SF+'_%d_%d_%d_%d_%d_%d_%d_%d'%v; e.save(W+nm+'.State'); pickle.dump((L,('R0' if rs<1332 else 'R1')+SF),open(nm+'.p','wb'))
e.close()
