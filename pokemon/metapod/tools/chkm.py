import sys,pickle,time; sys.path[:0]=['/mnt/project-files/bizhawk','/srv/bz/score']
from biz import Biz
w=int(sys.argv[1]); I=pickle.load(open('/srv/bz/w/met.p','rb')); e=Biz('mm%d%s'%(w,len(sys.argv)),'/srv/bz/w/met%d.bk2'%w,stop=False,secs=int(sys.argv[2])); t0=time.time()
N=I['base']+w; stops=[(N,'photo')]+([(N+a,s) for a,s in I['mk']] if len(sys.argv)>3 else []); f=0
for n,s in stops:
    while f<n: e.q('A'); f+=1
    e.c={}
    if s=='photo': P=e.rd(0x800B0598,0x3a0); print(w,'photo identical',bytes(P)==bytes(I['b']),bytes(P[:32])==bytes(I['b'][:32]),'%.0fs'%(time.time()-t0),flush=True)
    if len(sys.argv)>3: e.shot('/srv/bz/w/mm%d_%s.png'%(w,s))
print('done %.0fs'%(time.time()-t0)); e.close()
