from oracle import *
import glob,collections
out=sys.argv[1]; R=[]
for f in sorted(glob.glob(f'/tmp/w/{out}_*.p')): R+=pickle.load(open(f,'rb'))
ph=[p for r in R for p in r['ph']]; sc=iter(prun(ph)) if ph else iter([])
for r in R: r['sc']=[(a['score'],a['same'],*(lambda o:(a['clr'][o[0]],a['tot'][o[0]],a['clr'][o[1]],a['tot'][o[1]]))(sorted([i for i in range(12) if a['tot'][i]],key=lambda i:-a['tot'][i])[:2])) for a in (next(sc) for _ in r['ph'])]
pickle.dump(R,open(f'/tmp/w/scored_{out}.p','wb'))
best=[max([s[0] for s in r['sc']],default=0) for r in R]; n=len(R)
print('trials',n,'dance',sum(r['ds'] is not None for r in R),'got photo',sum(b>0 for b in best),*[(k,sum(b>=k for b in best)) for k in(4400,4430,4450,4470,4490,4500)],'median best',sorted(best)[n//2],'max',max(best))
if len(sys.argv)>2:
    for r,b in list(zip(R,best))[:int(sys.argv[2])]: print('hd%.1f ld%d hold%d dt%.1f mx%.0f my%.0f'%(r['hd'],r['ld'],r['hold'],r['dt'],r['mx'],r['my']),'thr',r['thr'] and r['thr'][0],'stop',r['stop'] and r['stop'][:3],'ds',r['ds'] and r['ds'][:2],r['shots'],r['sc'],r['end'])
