# top.py seed secs start(W|L) free : best possible photo when the layout may change. Rules: 102 apart, an eating Vulpix 330 or farther from the cart (else it flees), ground heights, real cart road
import sys; START,FREE=sys.argv[3],float(sys.argv[4]); src=open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]; exec(src)
import glob; from lib import mons_of,view_of
E=np.load('/tmp/road3.npy'); EAT=float(os.environ.get('EAT','330'))
if START in 'WH':
    Q0=[]
    for f in glob.glob('/srv/v/wrfit2_[1-4].p'): Q0+=pickle.load(open(f,'rb'))
    Q0.sort(key=lambda q:-q[0]); S0=[q[1] for q in Q0[:6]]; S0=[dict(c,p=[c['p'][1],c['p'][0],c['p'][2]],y=[c['y'][1],c['y'][0],c['y'][2]],a=[c['a'][1],c['a'][0],c['a'][2]]) for c in S0]
    A=[(7,float(t)) for t in T[7]]+[(3,float(t)) for t in T[3]]+[(a,float(t)) for a in(4,5,6) for t in T[a]]; AM=[(7,float(t)) for t in T[7]]
    if START=='H': S0=S0+[dict(c,a=[(2,8.),(7,30.),c['a'][2]]) for c in S0]; A=[(a,float(t)) for a in(2,3,4,5,6,7) for t in T[a]]; AM=[(a,float(t)) for a in(2,3,7) for t in T[a]]
else:
    b=pickle.load(open('/srv/v/ph_L4_5730.p','rb'))['b']; ms=mons_of(b)[:3]; e,at,*_=view_of(b); near=lambda a,t:(a,float(min(T[a],key=lambda u:abs(u-t)))); o=sorted(range(3),key=lambda i:math.dist((ms[i]['pos'][0],ms[i]['pos'][2]),(e[0],e[2])))
    ms=[ms[i] for i in o]; print([(q['anim'],q['time'],q['pos']) for q in ms],e); S0=[dict(eye=tuple(map(float,e)),p=[(q['pos'][0],q['pos'][2]) for q in ms],y=[q['yaw']%6.2832 for q in ms],a=[near(q['anim'] if q['anim'] in T else 2,q['time']) for q in ms],v=angles(e,at))]
    A=[(a,float(t)) for a in(2,3) for t in T[a]]; AM=A
exec('def run(t1):'+open('/srv/v/ceil2.py').read().split('def run(t1):')[1].split("if __name__")[0].replace('Te=120*(1-f)**2+3','Te=60*FREE*(1-f)**2+3').replace('range(40)','range(6)').replace('sz=1-.92*f','sz=FREE*(1-.94*f)'))
def obj(st,s,m):
    r=fast(s,st['eye'],at_of(st['eye'],*st['v']),m); v=[val(r.clr[i],r.tot[i]) for i in range(3)]; 
    x=2*v[0]+2*(r.posepts if r.idx==0 else 700)+v[1]+v[2]-(0 if r.idx==0 and r.framed else 400)
    x-=sum(max(0,102-math.dist(st['p'][i],st['p'][j]))*6 for i,j in((0,1),(0,2),(1,2)))
    for i in range(3):
        d=math.dist((st['eye'][0],st['eye'][2]),st['p'][i]); x-=max(0,(EAT if st['a'][i][0]==7 else 150)-d)*6
    return x,r
def new(): c=dict(S0[int(rg.integers(len(S0)))]); return c
if __name__=='__main__':
    for c in S0: s,m=build(c); x,r=obj(c,s,m); print('start',r.total,round(x),flush=True)
    end=time.time()+secs; O=[]; per=(secs-3)/float(os.environ.get('RUNS','3'))
    while time.time()<end-per*.6:
        v,c=run(time.time()+per); s,m=build(c); r=obj(c,s,m)[1]; O.append((r.total,v,c)); print(START,FREE,r.total,round(v),'size',r.size,'pose',r.posepts,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],'N',N,flush=True)
        pickle.dump(O,open('/srv/v/top_%s_%g_%d.p'%(START,FREE,seed),'wb'))
