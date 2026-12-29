import pickle,glob,re,math,sys
v=1; U=[0]
for i in range(20000): v=(v*0x343FD+0x269EC3)&0xffffffff; U.append(v>>16)
def out(i):
    r=U[i+1+(1,4,6)[U[i+1]*3>>16]]*10>>16; return 'A' if r<2 else 'g' if r<7 else '-'
def tab(p):
    T={}
    for f in glob.glob(f'/tmp/w/{p}*.np'):
        m=re.findall(rf'/{p}(\d+)\.np',f)
        if not m: continue
        t=dict(x for x in pickle.load(open(f,'rb')) if x[0]!='eye'); d=int(m[0]); sv=max(720,d+421)
        if t.get(sv,0)>1000: T[d]={k-(sv-720):out(i) for k,i in t.items() if k-(sv-720)>=880}
    return T
if __name__=='__main__':
    G=lambda n,s:[(k,math.exp(-k*k/2/s/s)/sum(math.exp(-q*q/2/s/s) for q in range(-n,n+1))) for k in range(-n,n+1)]
    for p in sys.argv[1:]:
        T=tab(p)
        for sd in (1.0,1.5):
            ge,gl=G(4,sd),G(6,3); best=[]
            for d in T:
                for L in range(888,1072,2):
                    q=sum(wa*wb for a,wa in ge for b,wb in gl if d+a in T and T[d+a].get(L+b)=='A'); best.append((round(q,2),d,L))
            best.sort(reverse=True); s=[]
            for b in best:
                if all(abs(b[1]-u[1])>1 or abs(b[2]-u[2])>10 for u in s): s.append(b)
                if len(s)==14: break
            print(p,len(T),'egg sd',sd,s)
