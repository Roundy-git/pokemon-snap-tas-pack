from bb import *
P={}
for l in open('/srv/bz/w/g.out'):
    try: n=int(l.split()[0]); P[n]=eval(l[l.index('('):])[0]
    except Exception: pass
def pos(n): a=n//20*20; f=(n-a)/20; return [P[a][i]*(1-f)+P[a+20][i]*f for i in range(3)]
e=BB('h'); menu(e); t0=time.time(); G=pickle.load(open('/srv/bz/w/g.log','rb'))[:7200]; best=None
for T,ld in [(7280,24),(7290,24),(7300,24),(7270,24),(7310,26),(7300,30),(7290,30),(7280,30),(7320,26)]:
    if time.time()-t0>78: break
    e.load('/srv/bz/w/n7200.st'); e.log=list(G); e.n=7200; sx=0; res='-'; vt=None
    while e.n<T+175:
        S=e.snap(); b='';x=0;y=0; n=e.n
        if 7204<=n<7208: b='C_Left'
        if 7228<=n<T+2:
            w=pos(T+ld); yaw=view(S)[0]; q=S['eye']; tb=math.degrees(math.atan2(w[0]-q[0],w[2]-q[2])); d=tb-yaw; want=max(-45,min(45,-d*6)); sx+=max(-6,min(6,want-sx)); x=int(sx) if abs(sx)>6 else 0
        if n==T: vt=(round(yaw,1),round(tb,1),S['eye'][2]//1)
        if T<=n<T+4: b='B'
        c=S['p'].get(5)
        if c and hex(c['an'])[-4:]=='2130' and res=='-': res=(n,[round(v) for v in c['P']])
        if 6 in S['p']: res=(res,'EVOLVED',n); break
        e.step(b,x,y)
    print(T,ld,vt,res,round(time.time()-t0),flush=True)
    if 'EVOLVED' in res and not best: best=1; e.save('/srv/bz/w/cz.st'); pickle.dump(e.log,open('/srv/bz/w/cz.log','wb')); break
e.close()
