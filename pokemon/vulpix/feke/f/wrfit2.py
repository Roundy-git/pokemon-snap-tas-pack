# wrfit2.py seed secs : refine the best fits, now also asking for the known score 980/1000/1740 with the right one as main
import sys; src=open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]; exec(src)
import glob; Q0=[]
for f in glob.glob('/srv/v/wrfit_[1-4].p'): Q0+=pickle.load(open(f,'rb'))
Q0.sort(key=lambda q:-q[0]); per=float(sys.argv[3]) if 0 else 26
obj1=obj
def obj(c,s,m):
    x,r=obj1(c,s,m); clr,tot=r.clr,r.tot; v=[val(clr[i],tot[i]) for i in range(3)]
    x-=1.5*abs(v[1]-980)+.8*abs(v[0]+v[2]-1740)+(0 if r.idx==1 and r.framed else 150); return x,r
def new():
    c=Q0[int(rg.integers(8))][1]; c=dict(c); c['p']=[(p[0]+rg.normal(0,6),p[1]+rg.normal(0,6)) for p in c['p']]
    if rg.random()<.5: c['a']=[c['a'][0],c['a'][1],AL_[rg.integers(len(AL_))]]; c['y']=[c['y'][0],c['y'][1],rg.uniform(0,6.283)]
    return c
end=time.time()+secs; Q=[]
while time.time()<end-per*.6:
    v,c=run(time.time()+per); s,m=build(c); o,r=masks(c,s,m); Q.append((v,c)); print(round(v),[float(round((a&b).sum()/(a|b).sum(),2)) for a,b in zip(o,M)],'score',r.total,'idx',r.idx,'size',r.size,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],flush=True)
    pickle.dump(Q,open('/srv/v/wrfit2_%d.p'%seed,'wb'))
