from n1 import *
tag=sys.argv[1]; g=H('v'+tag); t0=time.time(); B=dict(pre=12,dT=1,wait=46,mn=(0,-100,24),dM=1); R=[]
for kw in eval(sys.argv[2]):
    if time.time()-t0>50: print('skip',kw); continue
    L,s=mkn(last=None,**B,**kw); o,p=go2(g,L,4642,'m%s_4536'%tag,4537,trace=False,save={4640:'md%s_%d'%(tag,len(R))}); m=show(o,'main'); R.append((kw,m[-1])); print(tag,len(R)-1,kw,m[-1][1:],[(a[0],a[1]) for a in m[-4:-1]],flush=True)
g.e.close(); pickle.dump(R,open('n14_%s.p'%tag,'wb'))
