from fast import *
pop=pickle.load(open('/srv/bz/bfw/o1.p','rb'))[:150:15]+pickle.load(open('/srv/bz/bfw/o2.p','rb'))[:150:15]
for p in pop: a=fast(p[1]); print(a[0],p[2]['score'],a[2][:,3],a[2][:,2],p[2]['clr'][:3],p[2]['tot'][:3])
