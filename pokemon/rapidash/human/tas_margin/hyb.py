# hyb.py tag "overrides" : run a plan with human style throws, save records at several photo moments
import subprocess
import subprocess
from ph import *; from lab import lab
if __name__=='__main__':
    tag=sys.argv[1]; T=time.time(); W=[]
    for n,o in enumerate(sys.argv[3:]):
        if time.time()-T>75: print('skip',o); break
        B=sys.argv[2]; subprocess.run(['timeout','40','python3','hm.py','hy'+tag,'0','0','1','20','dict(dict(%s),%s)'%(B,o)],stdout=open('hy%s.o'%tag,'w'),stderr=subprocess.STDOUT)
        r=pickle.load(open('hm_hy%s.p'%tag,'rb'))[1][0]; inp=r['inp']; ks=[i for i,v in enumerate(inp) if v[0]=='A'][-1]+1
        d=D('hy'+tag,'S0',secs=60); d.ev=[]
        for b,x,y in inp[:ks]: d.step(b,x,y)
        d.sx=d.sy=0; d.save('HY'+tag); ev0=list(d.ev); R=[]; ev=None
        for kA in (310,312,314,316,318):
            d.load('HY'+tag); d.sx=d.sy=0
            while d.k<296: d.steer(.462,-.02,'',mx=75,sl=12,gain=420)
            while d.k<kA: d.step('Z',0,0)
            if ev is None: ev=ev0+[e for e in d.ev if e not in ev0]; s=snap(d)
            d.step('Z A',0,0); d.step('Z A',0,0)
            for i in range(6): d.step('Z',0,0)
            R.append((kA,.462,bytes(d.e.rd(0x800B0598,0x3a0))))
        d.e.close(); W.append((dict([(o,0)]),ks,ev,s,R)); pickle.dump(W,open('shm_h%s.p'%tag,'wb'))
