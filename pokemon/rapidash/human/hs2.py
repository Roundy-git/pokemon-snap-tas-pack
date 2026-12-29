# best photo per noisy run: coarse aims at one step, then refine; also what an aim error of ~3 px does
from hm import *
def go(fs,kph,nr=1):
    out=[]; rng=np.random.RandomState(4)
    for f in fs:
        if f=='': continue
        for n,r in enumerate(pickle.load(open('hm_%s.p'%f,'rb'))[1]):
            s=[x for x in r['S'] if x['k']==kph][0]; B=[]; J=[]
            for m in (P1,P2,P3):
                u=[v for v in s['P'] if v[0]==m][0]; b=math.atan2(u[3]-s['E'][0],u[5]-s['E'][2]); J+=[(b+y,q,m) for y in np.arange(-.27,.271,.045) for q in (-.03,)]
            O=prun([rec(s,*j) for j in J],n=2); L=sorted(zip([o['score'] if o['same'] else 0 for o in O],J),key=lambda t:-t[0])[:3]
            for it,st in ((0,.022),(1,.01)):
                K=[(j[0]+a*st,j[1]+c*st,j[2]) for _,j in L[:2] for a in (-1,0,1) for c in (-1,0,1)]; O=prun([rec(s,*j) for j in K],n=2); L=sorted(L+list(zip([o['score'] if o['same'] else 0 for o in O],K)),key=lambda t:-t[0])
            sb,j=L[0]; K=[(j[0]+.013*rng.randn(),j[1]+.013*rng.randn(),j[2]) for _ in range(6)]; O=prun([rec(s,*v) for v in K],n=2); h=[o['score'] if o['same'] else 0 for o in O]
            e=evs(r); u=[v for v in s['P'] if v[0]==P2][0]; out.append((f,n,sb,{P1:1,P2:2,P3:3}[j[2]],np.round(j[:2],3).tolist(),h,(e['p1'][-1:],e['p3'][-1:],e['p2'][-1:],round(s['p'],4)))); print(*out[-1],flush=True)
    return out
if __name__=='__main__': T=time.time(); o=go(sys.argv[1].split(','),int(sys.argv[2])); pickle.dump(o,open('hs2_%s_%s.p'%(sys.argv[1].replace(',','_'),sys.argv[2]),'wb')); b=[x[2] for x in o]; h=sum([x[5] for x in o],[]); print('best median %d max %d; human aim median %d p90 %d max %d; >=5680 %d/%d  %.0fs'%(np.median(b),max(b),np.median(h),np.percentile(h,90),max(h),sum(v>=5680 for v in h),len(h),time.time()-T))
