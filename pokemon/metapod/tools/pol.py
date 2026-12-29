import sys,glob,pickle; import sa; from sa import *
# state: ('L',t) low idle | ('H',t) high idle | ('F',n) n steps after a drop | ('R',y0,j) j steps after a jump from y0
NF=[149,149,149,146]
def conv(k,s):
    if s[0]=='L': return (0,s[1],0.)
    if s[0]=='H': return (2,s[1],0.)
    if s[0]=='F': return (1,int(s[1]*.5)%40,TOP[k]-2.97*s[1])
    return (1,int(s[2]*.5)%40,min(TOP[k]+2,s[1]+9.9*s[2]))
def rs(k,rng):
    u=rng.random()
    if u<.25: return ('L',rng.randrange(40))
    if u<.35: return ('H',rng.randrange(40))
    if u<.75: return ('F',rng.randrange(1,NF[k]))
    y0=LOW[k] if rng.random()<.5 else rng.uniform(LOW[k],TOP[k]); return ('R',y0,rng.randrange(1,max(2,int((TOP[k]-y0)/9.9))))
def nb(k,s,rng):
    if rng.random()<.2: return rs(k,rng)
    d=rng.choice([-3,-2,-1,1,2,3])
    if s[0] in 'LH': return (s[0],(s[1]+d)%40)
    if s[0]=='F': return ('F',min(NF[k]-1,max(1,s[1]+d)))
    return ('R',min(TOP[k],max(LOW[k],s[1]+rng.gauss(0,10))) if rng.random()<.5 else s[1],max(1,min(44,s[2]+rng.choice([-1,0,1]))))
def full(z): return dict(z,S=[conv(k,s) for k,s in enumerate(z['Q'])])
def evz(z):
    if any(s[0]=='R' and s[1]+9.9*s[2]>TOP[k]+10 for k,s in enumerate(z['Q'])): return 0
    return ev(full(z))
def st(x,rng,T):
    z=dict(x,Q=list(x['Q'])); g=rng.gauss; c=T/60+.04; u=rng.random()
    if u<.4: z['w']+=g(0,.03*c); z['p']+=g(0,.03*c)
    elif u<.7: 
        o=eye(z['m'],z['cp'],0); z['m']+=g(0,.012*c); z['cp']=min(1,max(0,z['cp']+g(0,.08*c))); n=eye(z['m'],z['cp'],0); z['w']+=math.atan2(P[3][0]-n[0],P[3][1]-n[2])-math.atan2(P[3][0]-o[0],P[3][1]-o[2])
    elif u<.77: z['y']=min(115,max(85,z['y']+g(0,6*c)))
    else: k=rng.randrange(4); z['Q'][k]=nb(k,z['Q'][k],rng)
    return z
if __name__=='__main__':
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); rng=random.Random(seed); t0=time.time(); B={}; nc=0
    while time.time()-t0<secs-4:
        x=dict(m=rng.uniform(.835,.865),cp=rng.uniform(.6,1),y=rng.uniform(85,115),Q=[rs(k,rng) for k in range(4)]); e=eye(x['m'],x['cp'],x['y']); x['Q'][3]=('F',rng.randrange(115,145)); x['w']=math.atan2(P[3][0]-e[0],P[3][1]-e[2]); x['p']=.15; q=evz(x); n=8000; nc+=1; t1=time.time()
        for i in range(n):
            if time.time()-t0>secs: break
            T=120*(1-i/n)**1.5+3; z=st(x,rng,T); v=evz(z)
            if v>=q or rng.random()<math.exp((v-q)/T):
                x,q=z,v
                if v>=4850: B[(v,round(z['w'],3),round(z['p'],3),tuple(z['Q']))]=(v,full(z),z['Q'])
    L=sorted(B.values(),key=lambda b:-b[0]); pickle.dump(L[:400],open(f'{sys.argv[3]}_{seed}.p','wb')); print(seed,nc,len(L),[b[0] for b in L[:3]])
