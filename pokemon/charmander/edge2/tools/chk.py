# score the final photo of crowd plans with the shared simulator and the game's own scorer
import sys; sys.path[:0]=['/tmp/r']
from rr import *
sys.path[:0]=['/srv/sim/s','/srv/bz/score']
import lib,search,ph
from score import prun
def mons_(M): return [dict(id=4,anim=int(a),time=float(int(t) if a in(3,8) else int(t)//2*2),pos=(x+7000,y,z-1000),yaw=yw,pose=106 if a==8 else 0,spec=0) for x,y,z,yw,a,t in M]
def polish(b):
    Tp,pp,o,M,E=b[2]; e=np.array(E)-np.array([-7000,0,1000.]); m=mons_(M); m.sort(key=lambda q:-(q['anim']==8)); s,me=lib.compose(2,4,m,e); return search.best_aim(s,me,e,seeds=[(o[1],o[2])]),e,m,Tp,pp
if __name__=='__main__':
    R=[]
    for f in sys.argv[2:]: R+=[(f,b) for b in distinct([x for x in pickle.load(open(f,'rb')) if x[0]],int(sys.argv[1]))]
    Q=[]
    for f,b in R: (v,y,p),e,m,Tp,pp=polish(b); Q.append((f,b,v,y,p,lib.record(2,4,e,search.at_of(e,y,p),m),Tp,pp,m))
    for q,o in zip(Q,prun([q[5] for q in Q])): print(q[0],'crowd',round(q[1][0]),'shared sim',q[2],'GAME',o['score'],'bonus',o['same'],'T%d p%.3f aim %.2f %.2f'%(q[6],q[7],q[3],q[4]),o['clr'][:6],o['tot'][:6],[(int(a[0]),round(a[1],2),round(a[2],2)) for a in q[1][1]],'main',[(round(x['pos'][0]),round(x['pos'][2]),x['anim'],int(x['time'])) for x in q[8]],flush=True)
