exec(open('nb4.py').read().split("e.load('/srv/bz/w/n5.State')")[0].replace("bs=[(6712,6844,6944),(6748,6852,6918),(6724,6830,6994)][k]","bs=0"))
import dfs, random
from dfs import r,adv,spray
CH=0
OUT=[]
def tgt(s,L,U,am,junk,cyc):
    if L-U<-53: return
    s,a=r(s,100)
    if not 10<=a<20: return
    s,b=r(s,100)
    if b>=20: return
    s,y=r(s,360)
    if not 222<=y<=268: return
    for o in (0,1):
        q=spray(s,L,U,am,o); q,c=r(q,100); q,d=r(q,360)
        if c>=50 and 184<=d<=234: OUT.append((U,L-U,o,y,d,junk,cyc))
dfs.target=tgt
def solve(s,T0,evs,last,umax=7885):
    global OUT; OUT.clear(); dfs.rec(T0,s,sorted(evs),last,[],[]); D={}
    for x in OUT:
        if x[0]<=umax: 
            kk=(x[0],x[3],x[4]); 
            if kk not in D or len(x[5])<len(D[kk][0][5]): D[kk]=[x]+D.get(kk,[])
            else: D[kk].append(x)
    return sorted(D.values(),key=lambda v:len(v[0][5]))
if __name__=='__main__':
    f='/srv/bz/w/pp%d.State'%k; e.load('/srv/bz/w/n5.State'); n0=len(e.log); ride([(6702,'C_Right'),(6910,'C_Left')]+CH,7040); e.save(f); pickle.dump(e.log[n0:],open('pp%d.log.p'%k,'wb'))
    rn=random.Random(k+10*int(sys.argv[1])); lo=open('pipe.txt','a')
    while time.time()-t0<100:
        a=rn.randrange(7044,7180); b=a+rn.randrange(18,110); ev=[(a,'C_Right'),(b,'C_Left')]
        if rn.random()<.35:
            c=b+rn.randrange(20,60)
            ev+=[(c,'A')]
        e.load(f); log0=len(e.log); C,F,ob=trace(e,ev,7520); up=[t for t,w in F if w=='up']
        cc=[c for c in C if c[0]>=7352][:1]; 
        T1,n1,s1=cc[0]; s=adv(int(s1,16),n1); up1=None
        # fixed up time: from H roll
        late=[c for c in C if 7300<=c[0]]
        Hc=[(T,60+r(int(q,16),180)[1]+T) for T,n,q in late if n==1]
        ob=ob or fob(e); hid=e.w(ob+0x50)&3
        l='%d %s calls %s up %s Hc %s p%.4f'%(k,ev,[(c[0],c[1]) for c in late],up,Hc,st(e)['p']); lo.write(l+'\n')
        if up: U1=up[0]
        else:
            q=[u for t,u in Hc if u>=7519 and t<7352]
            if len(q)!=1: print('amb',l); continue
            U1=q[0]
        sol=solve(s,7354,[(U1,'U',2),(7516,'A',1),(7678,'A',1),(7842,'A',1)],7330)
        for v in sol[:3]: 
            m='  SOL k%d %s U1 %d | U%d my%d fy%d %s junk%s cyc%s'%(k,ev,U1,v[0][0],v[0][3],v[0][4],[(x[1],x[2]) for x in v][:4],v[0][5],v[0][6]); print(m,flush=True); lo.write(m+'\n')
        lo.flush()
    e.close()
