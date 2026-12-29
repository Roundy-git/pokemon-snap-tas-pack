import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from t1 import *
S=[3180,3262,3378,3457,3528,3599,3723,3804,3947]
g=G('sv',60); g.load('ic3130')
for i in range(3131,4000):
    g.step(*L[i])
    if i>=S[0] and g.last<.001 and g.z.t%1==0:
        n=S.pop(0); g.save('q%d'%n); w=world(g); w.nrand=0; open('/srv/ga/st/w_q%d.wb'%n,'wb').write(bytes(w)); print(n,i,round(g.z.m,3),g.z.thr,dsc(w))
        if not S: break
g.e.close()
