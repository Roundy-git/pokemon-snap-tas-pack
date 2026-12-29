src=open('tree.py').read(); i=src.index("e.load('/srv/bz/w/n5.State')"); exec(src[:i])
lo=open('tree3.txt','a'); S0=int(pickle.load(open('nt0.p','rb'))[0][2],16); OF=inv(S0,BASE,400)
SP=[x[0] for x in spots.spots(0,3600,(220,270),(182,236))]; k==0 and print('SP',SP,flush=True)
def ps4(e): return e.w(0x80040F40)
def evaluate(q,T):
    s=ps4(e); X=inv(BASE,s,3600); 
    if X<0:
        X=-inv(s,BASE,400)
        if X==1: X=9999
    g=e.w(0x802D2980); T=e.w(0x80040CF4); near=[p for p in SP if 0<=p-X<=34]
    if g or not near: lo.write('%d T%d X%d g%x - %s\n'%(k,T,X,g>0,q)); lo.flush(); return X
    nx=info(None,s); T=e.w(0x80040CF4); s=ps4(e); X=inv(BASE,s,3600); lo.write('%d T%d X%d g0 nx%s %s\n'%(k,T,X,nx,q)); lo.flush()
    evs=[a for a in AMB if a[0]>T]+[nx]
    for v in solve(s,T,evs,max(T-10,7300))[:4]:
        m='  SOL X%d nx%s T%d | U%d my%d fy%d %s junk%s cyc%s | %s'%(X,nx[:2],T,v[0][0],v[0][3],v[0][4],sorted({(x[1],x[2]) for x in v}),v[0][5],v[0][6],q); print(m,flush=True); lo.write(m+'\n'); lo.flush()
    return X
def stepto(ev,Te):
    ev=sorted(ev); hold=0; b=''
    while 1:
        T=e.w(0x80040CF4)
        if T>=Te: return
        if hold<=0 and ev and T>=ev[0][0]: b=ev.pop(0)[1]; hold=3
        if hold>0: e.step(b); hold-=1
        else:
            for _ in range(max(1,min(8,(ev[0][0] if ev else Te)-T-1))): e.step()
while time.time()-t0<90:
    e.load('/srv/bz/w/n4.State'); q=[]; t=6042+rn.randrange(0,60); m=rn.randrange(0,13)
    ts=sorted(rn.sample(range(12),m)); q=[(6042+i*51+rn.randrange(0,4),'B') for i in ts]
    stepto(q,6712); T=e.w(0x80040CF4); e.save('/srv/bz/w/t2_%d.State'%k)
    ob=fob5()
    if not ob: print('no ob'); break
    X=evaluate(q,T); q0=q
    # grow by balls in block 5
    for rep in range(3):
        e.load('/srv/bz/w/t2_%d.State'%k); q=list(q0); t=6716
        for j in range(3):
            t+=rn.randrange(0,14); t=max(t,e.w(0x80040CF4)+1); q.append((t,'B')); stepto([(t,'B')],t+59); t+=58; X=evaluate(q,t)
            if time.time()-t0>100: break
        if time.time()-t0>90: break
print(k,'done'); e.close()
