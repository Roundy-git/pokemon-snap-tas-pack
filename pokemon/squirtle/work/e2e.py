# e2e.py STATE plan OUT [k0] : ride the whole plan; every piece ends 8 steps into the next action. Saves OUT_k (state) with OUT_k.wb
from ride import *
a,f,o=sys.argv[1:4]; TL=8
g=G('e'+o,300); g.load(a); w=ldb(open('st/%s.wb'%a,'rb').read()); w.nrand=0; w.step=0; I=pickle.load(open(f,'rb')); R=I[1]; print(I[0],I[2])
LL=[]; B=[]; z=cpw(w)
for x in R:
    l,z=lst(z,[x])[:2]; LL+=[tuple(u) for u in l]; B.append(len(LL))
t0=time.time(); pos=0
for k,x in enumerate(R):
    e=B[k]+TL if k<len(R)-1 else B[k]+1; L=(LL+[(0,0,0)])[pos:e]; ZE,i,note=feed(g,w,L,'e'+o,60); w=ZE[i]; print('%3d'%(time.time()-t0),k,x,i,len(L),show(w)); print('    ',dv(g,w)); 
    if [n for n in note if n[1]=='throw']: print('    ',[n for n in note if n[1]=='throw'][:3])
    if i<len(L): print(note[-12:]); break
    pos=e; sync(w,g); g.save('%s_%d'%(o,k)); open('st/%s_%d.wb'%(o,k),'wb').write(bytes(w))
g.e.close()
