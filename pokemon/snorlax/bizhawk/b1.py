from smooth import *
import pickle
i=int(sys.argv[1]); T0,R=pickle.load(open('/tmp/w/bz/clean.p','rb')); r=R[f'clean{i}']; F=1293; S1=1286
sys.argv=['x']; from build import fmt
z=[l for l in __import__('zipfile').ZipFile('/srv/bz/w/rngq/noball.bk2').read('Input Log.txt').decode().splitlines() if l.startswith('|')]
pre=z[:440]+[fmt(*r['in'][f]) for f in range(440,1500)]
mv=f'/srv/bz/w/hum/base{i}.bk2'; mkbk2.write(mv,pre); os.system('chown ubuntu '+mv)
def tail(A,B,pu=0,pn=0,zn=48,zs=152,s=232,end=20):
    co=(corr(110,bell(pu,pn),[0]*pn) if pu else [])+corr(zs,bell(A,max(1,min(zn,abs(A)//8))),bell(B,min(zn,abs(B)//8)))
    d={c[0]:c[1:] for c in co}; v=[]
    for f in range(S1,F+s+end):
        q=f-F; b='C_Down' if 0<=q<3 else ''
        if q>=140: b='Z'
        if q==s: b='Z A'
        if f<F: b=r['in'][f][0]
        v.append((b,)+d.get(q,(0,0)))
    return v
if __name__=='__main__':
    V={'p0':(0,0),'p70':(70,9),'p85':(85,10)}; M={k:dict(A=182,B=379,pu=u,pn=n) for k,(u,n) in V.items()}
    ph,lg=run(f'/srv/bz/w/hum/s1286_{i}.State',S1,{k:tail(**m) for k,m in M.items()},f'b1_{i}',make=S1,t=80,movie=mv)
    for k,p in ph.items(): print(i,k,info(p))
    pickle.dump((M,ph),open(f'/tmp/w/bz/b1_{i}.p','wb'))
