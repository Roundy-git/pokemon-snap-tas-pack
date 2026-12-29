import en2h; from en2h import *
R=pickle.load(open('/srv/jp/en2h.p','rb')); TOP={k:[i for i in np.argsort(-R[k])[:n]] for k,n in(('s',260),('5',160),('6',160))}
LO,HI=map(int,sys.argv[3:5]); TOP={'s':[i for i in range(len(R['s'])) if LO<=ST['s'][i][0]<=HI and R['s'][i]>=119],'5':[i for i in TOP['5'] if ST['5'][i][0]<HI-150],'6':[i for i in TOP['6'] if ST['6'][i][0]<HI-150]}
for k in TOP: TOP[k].sort()
def ev(x):
    i,j,k,m,y,p=x; e=eye(m,0); s,mt=compose('cave',4,[ST['s'][TOP['s'][i]][1],ST['5'][TOP['5'][j]][1],ST['6'][TOP['6'][k]][1]],e); q=fast(s,e,at_of(e,y,p),mt)
    if q.idx!=0 or not q.framed: return -1,q.total,None
    S_=2*val(q.clr[0],q.tot[0])+val(q.clr[1],q.tot[1])+val(q.clr[2],q.tot[2])+5200
    return .6*q.total+.4*S_,q.total,(list(q.clr)[:3],list(q.tot)[:3])
def run(a):
    seed,secs=a; g=np.random.default_rng(seed+100); out=[]; t0=time.time(); n=1500; L=[len(TOP[k]) for k in 's56']
    while time.time()-t0<secs:
        v=[int(g.integers(l)) for l in L]+[g.uniform(.385,.425),-1.35,0.]; c=ev(v); b=(c,v)
        for i in range(n):
            T=14*(1-i/n)**1.5+.4; w=list(v); r=g.random()
            if r<.45: h=int(g.integers(3)); w[h]=int(g.integers(L[h])) if g.random()<.35 else int(np.clip(w[h]+g.integers(-3,4),0,L[h]-1))
            if r>.35:
                sc=g.choice([.15,.5,1.5]); w[4]+=g.normal()*.01*sc; w[5]+=g.normal()*.012*sc
                if g.random()<.5: w[3]=float(np.clip(w[3]+g.normal()*.006*sc,.37,.45))
            d=ev(w)
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/T): v,c=w,d
            if d[0]>b[0][0]: b=(d,w)
        w=b[1]; out.append((b[0][1],round(b[0][0],1),[ST[k][TOP[k][w[h]]][0] for h,k in enumerate('s56')],[ST[k][TOP[k][w[h]]][1]['time'] for h,k in enumerate('s56')],[round(float(z),4) for z in w[3:]],b[0][2],w))
    return out
if __name__=='__main__':
    with Pool(4) as p: Q=sum(p.map(run,[(i+int(sys.argv[2]),int(sys.argv[1])) for i in range(4)]),[])
    Q.sort(key=lambda r:(-r[0],-r[1])); print(len(Q),[r[0] for r in Q[:30]]); [print(r[:6]) for r in Q[:10]]; pickle.dump(Q,open('/srv/jp/en3h_%s.p'%sys.argv[2],'wb'))
