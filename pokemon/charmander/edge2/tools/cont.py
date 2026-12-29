# cont.py TAG I OUT NEW secs : best real throws of climb.py -> search the rest from each -> save the best 3 as NEWa_(I+1), NEWb, NEWc
from drv import *
import glob,os
tag,I,out,new,secs=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],float(sys.argv[5]); inp0=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[0]
C=[]
for f in glob.glob('cl_%s_*.p'%out): C+=pickle.load(open(f,'rb'))
C.sort(key=lambda c:-c[0]); L=[]
for c in C:
    if all(abs(c[0]-l[0])>1 for l in L): L.append(c)
    if len(L)==16: break
with mp.get_context('fork').Pool(4) as pool: Q=pool.map(job,[(c[2],i*7+j,secs,list(c[5]) if j else None if not c[5] else list(c[5]),[25,70][j],c[4]+47) for i,c in enumerate(L) for j in range(2)],chunksize=1)
V=[]
for i,c in enumerate(L):
    s=np.frombuffer(c[2],cr.SM).copy(); f0=final(s,list(c[5])); z=max([(f0[0],f0[1]),(Q[2*i][0],Q[2*i][1]),(Q[2*i+1][0],Q[2*i+1][1])],key=lambda q:q[0]); V.append((z[0],c,z[1]))
V.sort(key=lambda v:-v[0]); print('after replanning',[(round(v[0]),round(v[1][0]),len(v[2])) for v in V])
P=L_=None
from lp import L as LP
P=LP('ct'+new,'/srv/bz/w/%s_%d.State'%(tag,I),60)
for k,v in zip('abc',V):
    P.e.load('/srv/bz/w/%s_%d.State'%(tag,I)); 
    for x in v[1][3][len(inp0):]: P.e.step(*x)
    t='%s%s_%d'%(new,k,I+1); P.e.save('/srv/bz/w/%s.State'%t); P.fr=[]; pickle.dump((v[1][3],v[1][4],v[2],v[0],v[1][2]),open(t+'.p','wb')); pickle.dump([(v[0],v[2])],open(t+'.pool','wb')); c=capS(P); s=np.frombuffer(v[1][2],cr.SM); print(t,round(v[0]),v[2],'replay T',P.T(),int(s[0]['T']),'crowd diff',cmpS(c,s),flush=True)
P.e.close()
