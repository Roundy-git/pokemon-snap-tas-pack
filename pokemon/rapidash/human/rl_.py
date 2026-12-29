from hm import *
A=[]
for f in sys.argv[1:]:
    R=pickle.load(open('hm_%s.p'%f,'rb'))[1]; O=prun([r['rec'] for r in R],n=3)
    for r,o in zip(R,O):
        e=evs(r); n=r['nz']; A.append(o['score']); print(f,o['score'],o['same'],o['clr'][:3],'p1',e['p1'],'p3',e['p3'],'p2',e['p2'],'| t',[n.get(x) for x in('t1','t2','t3','t4','tA','r2')],'aim %.3f %.3f'%(n.get('yA',0),n.get('qA',0)))
A=np.array(A); print(len(A),'median',np.median(A),'pct 25/75/90',np.percentile(A,[25,75,90]),'max',A.max(),'>=5400: %d >=5500: %d >=5600: %d >=5680: %d'%tuple((A>=t).sum() for t in(5400,5500,5600,5680)))
