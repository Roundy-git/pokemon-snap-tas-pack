import sys; sys.path[:0]=['/srv/sim/c']; A=sys.argv; sys.argv=['x','1']
from chk import *
R=[]
for n in range(6):
    s=np.frombuffer(pickle.load(open('G%d_8.p'%n,'rb'))[4],cr.SM).copy(); f=final(s,[]); b,bt=cr.new(),0
    v,T,q=evalx(s,[]); q=q.copy(); q_=[]
    # step the simulator over the moment and polish each step
    for k in range(-1,2):
        z=q.copy()
        if k>0: cr.run(z,2*k)
        M=mons(z[0]); E=eyeS(z); w,o=pano(E,M)
        if w<=0: continue
        (v2,y,p),e,m,Tp,pp=polish((w,[],(int(z[0]['T']),float(z[0]['p']),o,M,E))); R.append((n,round(w),v2,y,p,Tp,lib.record(2,4,e,search.at_of(e,y,p),m)))
for r,o in zip(R,prun([r[6] for r in R])): print('G%d'%r[0],'T',r[5],'crowd',r[1],'shared',r[2],'GAME',o['score'],'aim %.4f %.4f'%(r[3],r[4]),o['clr'][:6],o['tot'][:6])
