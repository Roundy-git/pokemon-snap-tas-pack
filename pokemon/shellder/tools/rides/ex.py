# run a planned stick list step by step in the game, compare with the plan. ex.py <PL tag> <start state> <which plans>
import sys,os; A=sys.argv; sys.argv=['x','none']
exec(open('/tmp/cl/sh3.py').read().split("if __name__=='__main__' and sys.argv[1] not in")[0])
os.chdir('/tmp/sh/s'); exec(open('/tmp/sh/s/pl.py').read().split("if __name__=='__main__'")[0].replace("def ang(q)","def ang(q)").replace("def sol(","def sol_(").replace("sol(wd","sol_(wd").replace("def run(","def prun_(").replace("def rel(","def rel_(").replace("rel(q)","rel_(q)")); os.chdir('/tmp/cl')
def ref(rec):
    q=qst(); o=[(q.blk+q.m,q.cp,wd(q).tolist(),ang(q))]
    for b,x,y in rec: co.step(q,b,x,y); o.append((q.blk+q.m,q.cp,wd(q).tolist(),ang(q)))
    return o
def go(g,st,rec,PH=None,extra=None,log=False,rows=None,stop=None):
    """feed step i's input until the cart has made step i"""
    g.e.load('/srv/st/%s.State'%st); g.e.c={}; g.inp=[]; g.par=st; g.ev={}; O=ref(rec); Q=[o[0] for o in O]; i=0; hit={}; base={}; D=[]; t0=time.time(); T0=g.T
    while time.time()-t0<60:
        q,l=g.q(); g.watch(); T=g.T
        j=min(range(max(0,i-1),min(len(Q),i+5)),key=lambda j:abs(Q[j]-q)); 
        if j!=i: i=j
        k=lambda n:T-g.ev[n][0] if n in g.ev else -99
        D.append((i,T-T0,round((q-Q[i])*1e5,2),round(l-O[i][1],4)))
        for n in (1,2,3):
            m=mon(g,n) if n in g.ev else None
            if m:
                d=wr(m['yaw']-k(n)*math.pi/90)
                if n not in base: base[n]=d
                if n not in hit and abs(wr(d-base[n]))>.2: hit[n]=(i,k(3))
        if rows is not None and i>=len(rec)-12:
            E,yv,pv=view(g.e); rows.append(dict(k=[k(n) for n in (1,2,3,4)],q=q,l=l,E=[float(z) for z in E],T=T,at=mon(g,3)['at'],view=(yv,pv),P={n:(m['x'],m['y'],m['z'],m['yaw'],m['at']) for n in (1,2,3,4) if n in g.ev for m in [mon(g,n)] if m},hit={n:i-a[0] for n,a in hit.items()},step=i))
        if i>=len(rec) or (stop and i>=stop): break
        b,x,y=rec[i]; bt=('R ' if b&0x10 else '')+('Z ' if b&0x2000 else '')+('A ' if b&0x8000 else '')+('B ' if b&0x4000 else '')
        if b&0x8000 or b&0x4000: g.th.append((i,aim(g.e)[1:],O[i][3],E_(g)))
        g.step(bt.strip(),x,y)
    return hit,D,O
E_=lambda g:[round(z,1) for z in cart(g.e)['eye']]
if __name__=='__main__':
    w=int(A[3]); g=G1('ex%d'%w,100); L=pickle.load(open('/tmp/sh/s/PL_%s.p'%A[1],'rb')); c,p,r=L[0]; rec=[]; prun_(p,rec); g.th=[]; rows=[]
    hit,D,O=go(g,A[2],rec,rows=rows)
    print(A[1],'plan launches',r['L'],'game',{n:v[0] for n,v in g.ev.items()},'hits step',hit,'plan S3 k3',r['s1'],'S1 k3',r['s2'],'throws',g.th)
    print('  drift',D[::40],D[-1]); w_=rows[-6]; print('  row',w_['k'],'q %.4f'%w_['q'],w_['hit'],w_['view'])
    pickle.dump(dict(rows=rows,cfg=p,rec=rec,inp=list(g.inp),hit=hit),open('/tmp/cl/st/ex_%s.x'%A[1],'wb')); g.e.close()
