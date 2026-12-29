from smooth import *
import pickle
T0,R=pickle.load(open('/tmp/w/bz/nbA.p','rb')); r=R['nbA']; F0=3630; S1=3622
_a=sys.argv; sys.argv=['x']; from build import fmt; sys.argv=_a
z=[l for l in __import__('zipfile').ZipFile('/srv/bz/w/rngq/noball.bk2').read('Input Log.txt').decode().splitlines() if l.startswith('|')]
pre=[fmt(b.replace('R','').strip() if b=='R' else ' '.join(w for w in b.split() if w!='R'),x,y) for b,x,y in map(parse,z[:197])]+[fmt(*r['in'][f]) for f in range(197,3630)]+[fmt('',0,0)]*60
mv='/srv/bz/w/hum/nbase.bk2'
def tail(F,A,B,s=232,zn=62,zs=150,end=20):
    co=corr(zs,bell(A,24),bell(B,min(zn,abs(B)//8))); d={c[0]:c[1:] for c in co}; v=[]
    for f in range(S1,F+s+end):
        q=f-F; b='C_Down' if 0<=q<3 else ''
        if q>=140: b='Z'
        if q==s: b='Z A'
        v.append((b,)+d.get(q,(0,0)))
    return v
if __name__=='__main__':
    mkbk2.write(mv,pre); os.system('chown ubuntu '+mv)
    M={f'F{F}':dict(F=F,A=182,B=1174) for F in(3630,3632)}
    ph,lg=run('/srv/bz/w/hum/s3622.State',S1,{k:tail(**m) for k,m in M.items()},'nb3',t=60,movie=mv)
    for k,p in ph.items(): print(k,info(p))
    pickle.dump((M,ph),open('/tmp/w/bz/b1_9.p','wb'))
