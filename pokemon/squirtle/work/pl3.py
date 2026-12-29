# ceiling with the cart only where this ride's cart really goes, everybody noticing, 110 apart, on the bank, apple in the middle drawn
import sys
from pl import *
import ph
w=ldb(open('st/pa.wb','rb').read()); PATH=[]; z=cpw(w)
for k in range(400):
    wstep(z,0,0,0); PATH.append((tuple(z.c.eye),z.c.blk+z.c.m))
PATH=[p for p in PATH if 1.075<p[1]<1.17]
BT={gt(*p,1)[0] for p in ((-528,229),(-528,339),(-638,329),(-637,220))}
class T: pass
def score(c):
    s,m=build(c); a=T(); a.state=2; a.kind=0xA3; ax,az=[sum(p[i] for p in c['p'])/4 for i in(0,1)]; a.pos=(ax,gh(ax,az,1)+8,az); z=T(); z.it=[a]
    s={k:v for k,v in s.items() if not k.startswith('_') or k=='_x'}; 
    apples(s,z); prep(s); return fast(s,c['eye'],at_of(c['eye'],*c['v']),m)
def pn(c): return pen(c)+sum(0 if gt(*p,1)[0] in BT else 400 for p in c['p'])
def job3(seed):
    rg=random.Random(seed); S=float(sys.argv[1]); out=[]; t00=time.time(); q=pickle.load(open(W+'c_p_Pa4_-1_32.p','rb'))[1]; c0=q[1] if isinstance(q[1],dict) else q[2]
    dx=[(p[0]-c0['eye'][0],p[1]-c0['eye'][2]) for p in c0['p']]; best=None
    for rs in range(2):
        L=[]
        for _ in range(60):
            e,m=rg.choice(PATH); r=rg.gauss(0,.5); C_,S_=math.cos(r),math.sin(r)
            if seed%2: P=[(e[0]+C_*x+S_*y,e[2]-S_*x+C_*y) for x,y in dx]; Y=[y+r for y in c0['y']]; v=(c0['v'][0]+r,c0['v'][1])
            else: P=[(-528,229),(-528,339),(-638,329),(-637,220)]; Y=[math.atan2(-582-p[0],284-p[1]) for p in P]; v=(math.atan2(-582-e[0],284-e[2]),.1)
            c=dict(eye=e,p=P,y=Y,a=[(9,float(rg.choice((4,8,12,16,28,30)))) for _ in P],v=v); L.append((score(c).total-pn(c),c))
        v,c=max(L,key=lambda q:q[0]); t0=time.time(); D=S/2
        while time.time()-t0<D:
            f_=(time.time()-t0)/D; Te=110*(1-f_)**2+2; z=1-.92*f_; k=dict(c); u=rg.random(); i=rg.randrange(4)
            if u<.3: k['v']=(c['v'][0]+rg.gauss(0,.05*z),c['v'][1]+rg.gauss(0,.04*z))
            elif u<.42:
                j=min(range(len(PATH)),key=lambda j:abs(PATH[j][0][0]-c['eye'][0])); k['eye']=PATH[max(0,min(len(PATH)-1,j+int(rg.gauss(0,12*z+1))))][0]
            elif u<.75: k['p']=list(c['p']); k['p'][i]=(c['p'][i][0]+rg.gauss(0,25*z),c['p'][i][1]+rg.gauss(0,25*z))
            elif u<.87: k['y']=list(c['y']); k['y'][i]=c['y'][i]+rg.gauss(0,.4*z)
            else: k['a']=list(c['a']); k['a'][i]=(9,near(9,max(0,min(40,c['a'][i][1]+rg.gauss(0,8*z)))))
            r=score(k); vv=r.total-pn(k)
            if vv>=v or rg.random()<math.exp((vv-v)/Te): c,v=k,vv
            if best is None or vv>best[0]: best=(vv,k,r.total,r.same)
    b=best; return seed,round(b[0]),b[2],'same',b[3],[a[1] for a in b[1]['a']],[(round(x),round(y)) for x,y in b[1]['p']],'eye',[round(x) for x in b[1]['eye']],b[1]
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job3,range(1,5))
    for r in R: print(*r[:-1])
    pickle.dump(R,open('pl3.p','wb')); print(BT,len(PATH))
