from hm import *
A=[]
for f in sys.argv[1:]:
    R=pickle.load(open('hm_%s.p'%f,'rb'))[1]; L=[(i,b) for i,r in enumerate(R) for b in r['recs']]; O=prun([b for _,b in L],n=3)
    for i,r in enumerate(R):
        e=evs(r); n=r['nz']; v=[o['score'] for (j,_),o in zip(L,O) if j==i]; A.append(max(v)); Y=[]
        for b in r['recs']: E=struct.unpack('>6f',b[8:32]); Y.append(round(math.atan2(E[3]-E[0],E[5]-E[2]),2))
        print(f,max(v),v,Y,'p1',e['p1'],'p3',e['p3'],'p2',e['p2'],'| t',[n.get(x) for x in('t1','t2','t3','t4','tA','r2')])
A=np.array(A); print(len(A),'median',np.median(A),'pct 25/75/90',np.percentile(A,[25,75,90]),'max',A.max(),'>=5400: %d >=5500: %d >=5600: %d >=5680: %d'%tuple((A>=t).sum() for t in(5400,5500,5600,5680)))
