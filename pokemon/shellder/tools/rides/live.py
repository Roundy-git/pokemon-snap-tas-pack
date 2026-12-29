# ride a plan in the game while the exact simulator runs beside it; every aim is solved again from the real state
import sys,os; B=sys.argv; sys.argv=['x','none']
exec(open('/tmp/cl/sh3.py').read().split("if __name__=='__main__' and sys.argv[1] not in")[0])
GV=globals()['view']; import types
ns={}; os.chdir('/tmp/sh/s'); exec(open('/tmp/sh/s/fl.py').read(),ns); os.chdir('/tmp/cl'); S=types.SimpleNamespace(**ns)
VO=eval(os.environ.get('VO','(0,0)')); A_=0x8000; B2=0x4000 if os.environ.get('BALL','1')=='1' else 0x8000; R_=0x10; Z_=0x2000
def bt(b): return (('R ' if b&R_ else '')+('Z ' if b&Z_ else '')+('A ' if b&A_ else '')+('B ' if b&0x4000 else '')).strip()
def live(g,st,p,NP,v,log=False,adt=0):
    """p plan, NP number of steps until the photo, v wanted view (yaw,pitch) on it"""
    a,XA,hA,qB,XB,hB,tC,n1,n2=p; rec=[]; pr=S.run(p,rec); LP=pr['L']; i0=LP[2]+tC; it1=LP[2]+n1; it2=LP[2]+n2
    g.e.load('/srv/st/%s.State'%st); g.e.c={}; g.inp=[]; g.par=st; g.ev={}; z=S.qst(); n=0; plan=dict(enumerate(rec[:i0])); used=[]; hit={}; base={}; rows=[]; info={}; exp=None; dirty=True; t0=time.time(); L=[None]*4
    # start: align the simulator's place with the game
    dq=g.q()[0]-(z.blk+z.m); info['start']=dq; lagf=[]; pos=[]; up=(R_,0,0)
    while time.time()-t0<70:
        # what to do next
        if n>=NP+adt: break
        if n>=NP: plan[n]=(R_|Z_,0,0); dirty=False
        ks=[n-l for l in LP]
        if n>=i0 and n not in plan or dirty and n>=i0:
            if n<it1: b=S.aim2(z,it1-n,2,ks); [plan.__setitem__(n+j,(R_,b[1],b[2])) for j in range(it1-n)]; plan[it1]=(R_|A_,0,0); info['a1']=(round(b[0],1),b[1],b[2],b[3],it1-n)
            elif n==it1: plan[n]=(R_|A_,0,0)
            elif n<it2: b=S.aim2(z,it2-n,0,ks); [plan.__setitem__(n+j,(R_,b[1],b[2])) for j in range(it2-n)]; plan[it2]=(R_|B2,0,0); info['a2']=(round(b[0],1),b[1],b[2],b[3],it2-n)
            elif n==it2: plan[n]=(R_|B2,0,0)
            else:
                rc,e,c=S.tail2(z,NP-n,v,z0=bool(up[0]&Z_ or used and used[-1][0]&Z_),dmax=6); [plan.__setitem__(n+j,u) for j,u in enumerate(rc)]; info['tail']=([round(x,4) for x in e],[round(x) for x in c],NP-n)
            dirty=False
        u=plan[n]; g.step(bt(u[0]),u[1],u[2]); q,l=g.q(); g.watch()
        # how many steps did the game make in this frame
        c=[S.cpy(z)]; [c.append(S.cpy(c[-1])) or S.co.step(c[-1],*u) for _ in range(3)]; z0=S.cpy(z); e=[abs(w.blk+w.m+dq-q) for w in c]; m=int(np.argmin(e)); info['err']=max(info.get('err',0),e[m]) ; z=c[m]
        if m!=1: lagf.append((n,m))
        seqs=[[u]*m]
        if m:
            import itertools
            _,vy,vp=GV(g.e); _,ay,ap=aim(g.e); best=None; pool=list(dict.fromkeys([u,up,plan.get(n+1,u)]))
            for sq in ([ [u]*m ]+[list(x) for x in itertools.product(pool,repeat=min(m,3))]):
                y_=S.cpy(z0)
                for x in sq: S.co.step(y_,*x)
                a_=S.ang(y_); b_=S.view(y_); er=abs(wr(b_[0]-vy))+abs(b_[1]-vp)+(0 if u[0]&Z_ else .5*(abs(wr(a_[0]-ay))+abs(a_[1]-ap)))
                if best is None or er<best[0]-1e-4: best=(er,sq,y_)
            if best[1]!=[u]*m: lagf.append((n,'used',best[1],round(best[0],5)))
            info.setdefault('ve',[]).append((n,round(best[0],5))); z=best[2]; u_l=best[1]
        else: u_l=[]
        up=u
        if any(plan.get(n+j)!=x for j,x in enumerate(u_l)): dirty=True
        used+= u_l; n+=m; T=g.T
        for i in (1,2,3):
            mo=mon(g,i) if i in g.ev else None
            if mo:
                k_=T-g.ev[i][0]; d=wr(mo['yaw']-k_*math.pi/90); base.setdefault(i,d)
                if i not in hit and abs(wr(d-base[i]))>.2: hit[i]=n
        if n>=NP-1 and m: rows.append(dict(n=n,q=q,l=l,E=[float(x) for x in GV(g.e)[0]],view=GV(g.e)[1:],T=T,at=mon(g,3)['at'],P={i:(mo['x'],mo['y'],mo['z'],mo['yaw'],mo['at']) for i in (1,2,3,4) if i in g.ev for mo in [mon(g,i)] if mo}))
    info.update(n=n,hit={i:NP-h for i,h in hit.items()},lag=lagf,simview=[round(x,4) for x in S.view(z)],LP=LP,ev={i:e[0] for i,e in g.ev.items()}); return rows,info,used
def photo(g):
    g.step('Z A R'); g.step('Z A R')
    for _ in range(6): g.step('Z R')
    return bytes(g.e.rd(0x800B0598,0x3a0))
if __name__=='__main__':
    sys.path.insert(0,'/srv/bz/score'); from score import prun; import struct
    w=B[1]; tag=B[2]; g=G1('lv%s'%w,100)
    for a in B[3:]:
        j,st,adt,fw=a.split(':'); adt=int(adt); fw=int(fw); s,(p,r),m,d,v=pickle.load(open('/tmp/sh/s/RP2_%s.p'%tag,'rb'))[int(j)]; NP=r['n']-len(r['rows'])+m+1; p=list(p); p[7]+=int(os.environ.get('DN1','0')); p[8]+=int(os.environ.get('DN2','0')); rows,info,used=live(g,st,p,NP,(v[6]+VO[0],v[7]+VO[1]),adt=adt); [g.step('Z R') for _ in range(fw)]; b=photo(g); sc=prun([b],n=1)[0]; f=struct.unpack('>8f',b[:32]); t=[f[5+i]-f[2+i] for i in range(3)]; t=t if any(t) else [0,0,1]
        E0=S.wd; eg=[round(f[2]+6000,1),round(f[4]-3500,1)]; ew=[round(z,1) for z in r['rows'][m][6:9]]; print(tag,j,st,'adt',adt,fw,'eye photo',eg,'want',ew,'d',d,'sim',round(s),'=> GAME',sc['score'],'same',sc['same'],sc['clr'][:4],'hits ago',info['hit'],'S3 throw',info.get('a1'),'S1 throw',info.get('a2'),'tail',info.get('tail'),'q %.4f'%rows[-1]['q'],'photo view %.3f %.3f'%(math.atan2(t[0],t[2]),math.asin(t[1]/math.sqrt(sum(x*x for x in t)))),'want %.3f %.3f'%(v[6]%6.283,v[7]),'live',[round(x,3) for x in rows[-1]['view']],info['simview'],'maxerr %.1e'%info['err'],'odd',[x for x in info['lag'] if x[1]=='used' or x[1]>1],'view err',len([x for x in info['ve'] if x[1]>1e-3]),'ev',info['ev'],info['LP'],flush=True)
        its=[struct.unpack('>I3f',b[0x140+16*z:0x150+16*z]) for z in range(4)]; print('   items in photo',[(hex(z[0]),round(z[1]+6000),round(z[2]),round(z[3]-3500)) for z in its if z[0]>>16 not in (0xff00,)],flush=True)
        pickle.dump(dict(b=b,p=p,r=r,m=m,d=d,v=v,inp=list(g.inp),st=st,sc=sc,rows=rows,info=info,used=used),open('/tmp/cl/st/live_%s_%s_%s_%d%d%s.x'%(tag,j,st,adt,fw,os.environ.get('SUF','')),'wb'))
    g.e.close()
