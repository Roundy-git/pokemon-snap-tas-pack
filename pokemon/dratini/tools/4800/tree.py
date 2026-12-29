exec(open('pip2.py').read().split("if __name__=='__main__':")[0])
rn=random.Random(k+100*int(sys.argv[2]))
import spots
SP=[x[0] for x in spots.spots(0,1300)]; print(k,'spots',SP) if k==0 else 0
AMB=[(t,'A',1) for t in(6834,6862,6998,7024,7162,7188,7324,7352,7516,7678,7842)]
lo=open('tree.txt','a'); W='/srv/bz/w/tr%d_%%d.State'%k
def info(S,s):
    T=e.w(0x80040CF4); ud=e.w(ob+0x58)
    if F4(ob): return (T+e.w(ud+0x090),'U',2)
    t=e.rf(ob+0x4c); e.step(); e.step(); r2=e.rf(ob+0x4c)-t
    a=min(range(3),key=lambda i:abs(r2-(1.,1.3,.8)[i])); return (T+(130 if a==0 else 70 if a==1 else 162)-round(t/(.5,.65,.4)[a]),'H',1)
e.load('/srv/bz/w/n5.State'); e.step(); ob=fob5(); T=e.w(0x80040CF4)
S=runto([(6702,'C_Right')],6712,[ob,F4(ob),None]); e.save(W%0); pool=[dict(i=0,T=6712,N=-1,S=S,q=[],d=0)]; ni=1; nr=0; turned=False
while time.time()-t0<100:
    hot=[p for p in pool if any(76<=x-p.get('X',-999)<=112 for x in SP)]; nd=rn.choice(hot) if hot and rn.random()<.55 else rn.choice(pool[-12:] if rn.random()<.7 else pool); e.load(W%nd['i']); 
    t=nd['T']+rn.randrange(1,16); Te=t+47; ev=[(t,'B')]
    if nd['T']<=6910<Te+3: ev=[(t,'B'),(max(6910,t+5),'C_Left')]; Te=max(Te,ev[1][0]+4)
    try: S=runto(ev,Te,[ob,nd['S'][1],nd['S'][2]])
    except Exception as ex: print('ex',ex); continue
    # block change moves nothing in the object address
    s=e.w(0x80040F40); N=inv(BASE_,s,1600) if (BASE_:=None) else None
    # stream position measured from the state before any ball
    if nr==0: S0=int(pickle.load(open('nt0.p','rb'))[0][2],16)
    N=inv(S0,s,2600); nr+=1; g=e.w(0x802D2980)
    e.save(W%ni); q=nd['q']+ev; pool.append(dict(i=ni,T=e.w(0x80040CF4),N=N,S=S,q=q,d=nd['d']+1)); ni+=1
    X=N-OFFS if (OFFS:=inv(S0,BASE,400))>=0 else None
    pool[-1]['X']=X if X is not None else -999
    T=e.w(0x80040CF4); nx=info(S,s)
    if T>7560 or g: pool.pop() if T>7560 else None
    good=[p for p in SP if 0<=p-X<=17] if X is not None else []
    lo.write('%d T%d X%d d%d g%x nx%s %s\n'%(k,T,X,nd['d']+1,g,nx,q)); lo.flush()
    if good and nx and not g and nx[0]>T:
        evs=[a for a in AMB if a[0]>T]+[nx]
        for v in solve(s,T,evs,max(T-10,7300))[:4]:
            m='  SOL %s X%d nx%s T%d | U%d my%d fy%d %s junk%s cyc%s'%(q,X,nx[:2],T,v[0][0],v[0][3],v[0][4],sorted({(x[1],x[2]) for x in v}),v[0][5],v[0][6]); print(m,flush=True); lo.write(m+'\n'); lo.flush()
print(k,'nodes',ni); e.close()
