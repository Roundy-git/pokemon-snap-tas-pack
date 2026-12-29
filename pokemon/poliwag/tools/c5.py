from lib import *
k=int(sys.argv[1]);e=open_('c5%d'%k); t0=time.time()
V=eval(sys.argv[2]) # (throw T, n, x, yst, Rstart)
for v in V[k::3]:
    if time.time()-t0>95: print('timeout before',v); break
    tt,n,x,y,rs=v
    e.load(W+'R1.State'); L=[]; thr=0; land=None; call=None
    def st(*a): e.step(*a); L.append(a)
    while T(e)<1405:
        t=T(e); b='R' if t>=rs else ''
        if t>=tt and not thr: thr=1; st((b+' B').strip(),x if n else 0,y if n else 0)
        elif t>=tt-n and not thr: st(b,x,y)
        else: st(b)
        if t<tt+30: continue
        it=items(e); m=mons(e); q=it[-1]['p'] if it else None
        if 0 in m: call=(AN.get(m[0]['anim'],hex(m[0]['anim'])),T(e),round(m[0]['x']),round(m[0]['z']),round(m[0]['yaw'],2)); 
        if call and m[0]['at']>1.5: break
        if q and q[1]<=12.1 and not land: land=(T(e),round(q[0]),round(q[2]))
        if not call and land and T(e)>land[0]+4: break
    c=cart(e); print(v,'land',land,'call',call,'p %.4f'%c['p'],round(time.time()-t0),flush=True)
    if call and call[0]=='a2': nm='C_%d_%d_%d_%d_%d'%v; e.save(W+nm+'.State'); pickle.dump(L,open(nm+'.p','wb'))
e.close()
