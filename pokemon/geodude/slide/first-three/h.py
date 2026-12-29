# closed loop herding: h.py <tag> <instate> <seed> <tx,tz> <T> [end offset after landing] [na]
from sr2 import *
import subprocess,os
sys.path.insert(0,'/tmp/w'); from sh1 import ground
class A2(Aim):
    def __init__(s): Aim.__init__(s,lim=70,sl=20,K=700)
def trk(log,sfx): return [(l[0],p[2],p[4],p[5]) for l in log for p in l[3] if p[1][-4:]==sfx]
def modes(log,chain):
    """infer sim start from the object log"""
    g=trk(log,'abe8'); s=trk(log,'5eb0'); now=log[-1][0]; gx,gy,gz=g[-1][1]
    # geodude: last time it was up on the wall
    up=[t for t,p,_,_ in g if p[1]>ground(p[0],p[2])[0]+25 or p[1]>280]; tu=up[-1] if up else -9999
    if gy>280 and tu>=now-8 and math.hypot(gx-896,gz-1823)<40: ph,c=0,0
    else: c=now-tu; ph=1 if c<94 else 2
    sx,_,sz=s[-1][1]; mv=[t for a,b in zip(s,s[1:]) for t in [b[0]] if math.hypot(b[1][0]-a[1][0],b[1][2]-a[1][2])>.5*(b[0]-a[0])*2.0]
    last=mv[-1] if mv else -9999; on=0; eat=0; ax=az=0
    if chain['ap']:
        ax,az=chain['ap'][-1][1:3]; d=math.hypot(ax-sx,az-sz)
        if now-last<=8 and d>58: on=1
        elif d<75: eat=max(0,150-(now-max(last,chain['ap'][-1][0])))
    return ph,c,gx,gz,sx,sz,eat,on,ax,az
def sim(tg,T,na,secs,seed,M,mint):
    o=subprocess.run(['/tmp/w/c/hm9',M['k'] if 0 else '0',str(tg[0]),str(tg[1]),str(T),str(na),str(secs),str(seed)]+['%g'%q for q in M]+[str(mint),'0'],capture_output=True,text=True).stdout
    h=o.split('[')[0].split(); P=[tuple(float(x) for x in q.split(']')[0].replace(',',' ').split()) for q in o.split('[')[1:]]; return float(h[0]),float(h[2]),h[3],P
def ext(tag,st,n):
    ch=pickle.load(open('/srv/bz/j/H%s.p'%st,'rb')); e=Biz('h'+tag,secs=90); r=RT(e,st); r.last=0; e.log=[]; t1=T(e); hold(r,t1+n); e.save('/srv/bz/w/H%s.State'%tag); pickle.dump({'log':ch['log']+r.L,'ap':ch['ap'],'keys':ch['keys']+[(st,list(e.log))]},open('/srv/bz/j/HH%s.p'%tag,'wb')); print('plan-ext',tag,cart(e)[1],[round(q) for q in modes(ch['log']+r.L,ch)]); e.close()
if __name__=='__main__' and sys.argv[1]=='ext': ext(*sys.argv[2:4],int(sys.argv[4])); sys.exit()
if __name__=='__main__':
    tag,st,seed,tg,Tm=sys.argv[1],sys.argv[2],int(sys.argv[3]),eval(sys.argv[4]),int(sys.argv[5]); MT=95; eo=int(sys.argv[6]) if len(sys.argv)>6 else 30; na=int(sys.argv[7]) if len(sys.argv)>7 else 6
    ch=pickle.load(open('/srv/bz/j/H%s.p'%st,'rb')); log=ch['log']; M=modes(log,ch); now=log[-1][0]
    T0=time.time(); s0,at,ps,P=sim(tg,Tm,na,12,seed,M,MT)
    e=Biz('h'+tag,secs=90); r=RT(e,st); r.last=0; t1=T(e); e.log=[]; ta,X,Z=P[0]; gy=ground(X,Z)[0]
    E=ang(e)[2]; d=math.hypot(X-E[0],Z-E[2]); W=(X-35*(X-E[0])/d,gy+12,Z-35*(Z-E[2])/d); fl=d/25.4+5; go=t1+ta-fl
    settle(r); face(r,W); r.am=A2()
    while r.t()<go-34:   # rough aim early, then hold the cart with paired C presses that cancel out
        q=solve(e,ang(e)[2],W); c=curdir(e,ang(e)[2])
        if not q or max(abs(wrap(q[0]-c[0])),abs(q[1]-c[1]))<.03: break
        r.st('',*r.am.go(wrap(q[0]-c[0]),q[1]-c[1]))
    if go-24-r.t()>34: spin(r,go-24)
    settle(r); tmp='/srv/bz/w/HT%s.State'%tag; e.save(tmp); base=(list(e.log),list(r.L),r.last,list(r.th)); best=None; D=[X-E[0],Z-E[2]]; W=[X-100*D[0]/d,gy-20,Z-100*D[1]/d]; res=[]
    for k in range(5):
        if time.time()-T0>66: break
        if k: e.load(tmp); e.log=list(base[0]); r.L=list(base[1]); r.last=base[2]; r.th=list(base[3])
        W[1]=ground(W[0],W[2])[0]-20; r.am=A2(); th=r.fire(W,btn='A',tmin=go,tmax=max(T(e),go)+70,tol=.006); n0=len(r.L)
        while r.t()<th+fl+eo: r.st()
        it=[(l[0],l[4]) for l in r.L[n0+3:] if l[4]]; ap=(it[-1][1] or [(0,0,0)])[-1] if it else (0,0,0)
        if math.dist((ap[0],ap[2]),(X,Z))>900: ap=(X+300,0,Z)
        ch2={'log':log+list(r.L),'ap':ch['ap']+[(th+fl,ap[0],ap[2])],'keys':ch['keys']+[(st,list(e.log))]}; M2=modes(ch2['log'],ch2); s1,at1,ps1,P1=sim(tg,Tm-(r.t()-t1),na,4,seed+50+k,M2,95)
        res.append((round(s1),round(ap[0]-X),round(ap[2]-Z)))
        if best is None or s1<best[0]:
            best=(s1,at1,ps1,P1,M2,ap,th+fl-t1,r.t()-t1,round(cart(e)[1],3),r.th[-1][2:4]); e.save('/srv/bz/w/H%s.State'%tag); pickle.dump(ch2,open('/srv/bz/j/HH%s.p'%tag,'wb'))
        W[0]-=.8*(ap[0]-X); W[2]-=.8*(ap[2]-Z)
    e.close(); b=best
    print(tag,st,'plan %.0f@%.0f (%d,%d)@%d'%(s0,at,X,Z,ta),'tries',res,'BEST landed (%d,%d)@%d'%(b[5][0],b[5][2],b[6]),b[9],'m',b[8],'end',b[7],'M',[round(q) for q in b[4]],'NEXT %.0f@%.0f %s'%b[:3],[tuple(map(round,q)) for q in b[3][:2]])
