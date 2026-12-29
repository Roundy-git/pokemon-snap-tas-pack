# tri.py seed secs qlo qhi : three Vulpix round ONE apple (102 apart, facing it), front one knocked over. Where on the course does that photo score best?
import sys; a_=sys.argv[:]; src=open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]; exec(src)
E=np.load('/tmp/road3.npy'); lo,hi=float(a_[3]),float(a_[4]); E=E[(E[:,3]>=lo)&(E[:,3]<=hi)]; O=[]; CY=int(a_[5]); DR=float(a_[6])
FT=[8.,12.,16.,20.,24.,28.,32.]; ET=[float(t) for t in T[7]]
def mk(p):
    e=E[int(p['e'])][:3]; ax=e[0]+p['d']*math.sin(p['b']); az=e[2]+p['d']*math.cos(p['b']); P=[];Y=[]
    for i in range(3):
        an=p['f']+i*2.0944+p['da'][i]; r=max(47,59.5+p['dr'][i]); x,z=ax+r*math.sin(an),az+r*math.cos(an); P.append((x,z)); Y.append((an+math.pi+(p['cy'] if i==2 else 0))%6.2832)
    return dict(eye=tuple(e),p=P,y=Y,a=[(7,p['t'][0]),(7,p['t'][1]),(4,p['t'][2])],v=p['v'])
def ob(c,s,m):
    r=fast(s,c['eye'],at_of(c['eye'],*c['v']),m); v=[val(r.clr[i],r.tot[i]) for i in range(3)]; pp=[1000,1000,800]; k=r.idx; x=(v[k]+pp[k] if k>=0 and k<3 else 700)+(sum(v)+(pp[k] if 0<=k<3 else 0))-(0 if r.framed else 400)
    e=c['eye']
    for i in range(3):
        for j in range(i): x-=max(0,102-math.dist(c['p'][i],c['p'][j]))*8
    for i in(0,1): x-=max(0,336-math.dist((e[0],e[1]-100,e[2]),(c['p'][i][0],gh(*c['p'][i]),c['p'][i][1])))*8
    x-=max(0,215-math.dist((e[0],e[2]),c['p'][2]))*4; return x,r
def ini():
    e=E[rg.integers(len(E))]; i=rg.integers(len(E)); e=E[i][:3]; b=rg.uniform(0,6.283); d=rg.uniform(300,340); ax,az=e[0]+d*math.sin(b),e[2]+d*math.cos(b)
    return dict(e=int(i),d=d,b=b,f=b+math.pi-2*2.0944+rg.normal(0,1.5),da=[0,0,0],dr=[0,0,0],cy=rg.uniform(-3.1,3.1) if CY else 0,t=[30.,30.,20.],v=angles(e,(ax,gh(ax,az)+45,az)))
end=time.time()+float(a_[2])-2; per=17
while time.time()<end-per*.6:
    B=[]
    for _ in range(120): p=ini(); c=mk(p); s,m=build(c); B.append((ob(c,s,m)[0],p))
    v,p=max(B,key=lambda q:q[0]); c=mk(p); s,m=build(c); b=(v,p); t0=time.time(); te=t0+per
    while time.time()<te:
        f=(time.time()-t0)/per; Te=100*(1-f)**2+3; sz=1-.93*f; k=dict(p); r=rg.random()
        if r<.35: k['v']=(p['v'][0]+rg.normal(0,.06*sz),p['v'][1]+rg.normal(0,.05*sz))
        elif r<.5:
            d=((E[:,:3]-E[p['e']][:3])**2).sum(1); o=np.argsort(d)[:int(4+60*sz)]; k['e']=int(o[rg.integers(len(o))]); 
        elif r<.62: g=rg.normal(0,.12*sz); k['b']=p['b']+g; k['v']=(p['v'][0]+g,p['v'][1]); k['f']=p['f']+g
        elif r<.7: k['d']=p['d']+rg.normal(0,20*sz)
        elif r<.76: k['f']=p['f']+rg.normal(0,.3*sz)
        elif r<.8: k['cy']=p['cy']+(rg.normal(0,.6*sz) if CY else 0)
        elif r<.95: i=rg.integers(3); k['da']=list(p['da']); k['dr']=list(p['dr']); k['da'][i]=float(np.clip(p['da'][i]+rg.normal(0,.5*sz),-9,9)); k['dr'][i]=float(np.clip(p['dr'][i]+rg.normal(0,40*sz),-12,DR))
        else: i=rg.integers(3); k['t']=list(p['t']); k['t'][i]=ET[rg.integers(len(ET))] if i<2 else FT[rg.integers(len(FT))]
        c=mk(k)
        if r>=.95: s2,m2=build(k and c)
        else:
            s2,m2=s,m
            for i in range(3): move(s,m,i,(c['p'][i][0],gh(*c['p'][i]),c['p'][i][1]),c['y'][i])
        x=ob(c,s2,m2)[0]
        if x>=v or rg.random()<math.exp((x-v)/Te): p,v,s,m=k,x,s2,m2
        if v>b[0]: b=(v,p)
    c=mk(b[1]); s,m=build(c); r=ob(c,s,m)[1]; e=c['eye']; O.append((r.total,b[0],b[1],c,E[b[1]['e']][3])); print(r.total,round(b[0]),'q 3.%03d'%(E[b[1]['e']][3]*1000),'i',r.idx,'clr',list(r.clr)[:3],list(r.tot)[:3],'d',[round(math.dist((e[0],e[2]),x)) for x in c['p']],'p',[tuple(round(float(u)) for u in x) for x in c['p']],'eye',[round(float(x)) for x in e],'h',[round(gh(*x)) for x in c['p']],b[1]['t'],'apple',[round(59.5+x) for x in b[1]['dr']],'cy',round(b[1]['cy'],1),flush=True)
    pickle.dump(O,open('/srv/v/tr2_%s_%s_%s.p'%(a_[1]+'_'+a_[5],a_[3],a_[4]),'wb'))
