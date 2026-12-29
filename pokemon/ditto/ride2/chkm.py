import pickle; from b import *
w=int(sys.argv[1]); I=pickle.load(open('/srv/bz/w/dit.p','rb')); b=I['b']; e=Biz('dm%d'%w,'/srv/bz/w/dit%d.bk2'%w,stop=False,secs=int(sys.argv[2])); t0=time.time()
N=I['base']+w; stops=[(N,'photo')]+([(N+a,s) for a,s in I['mk']] if len(sys.argv)>3 else []); f=0
for n,s in stops:
    while f<n: e.q('A'); f+=1
    e.c={}
    if s=='photo': P=e.rd(0x800B0598,0x3a0); print(w,'photo identical to the one scored',bytes(P)==bytes(b),bytes(P[:32])==bytes(b[:32]),'%.0fs'%(time.time()-t0),flush=True)
    e.shot('/srv/bz/w/dim%d_%s.png'%(w,s))
print('done %.0fs'%(time.time()-t0)); e.close()
