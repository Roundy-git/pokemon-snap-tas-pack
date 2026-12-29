from drv import *
import random
def go(tag,st,inp,plan,want,lt=None,i0=0,tries=5,lim=100):
    """plays throw plan[0]; several tries, keeps the one whose real state scores best with the rest of the plan"""
    t0=time.time(); P=L(tag,st,lim+30); P.inp=list(inp); P.lt=lt or P.T()-60; a=plan[0]; rest=plan[1:]; pre=P.T(),len(P.inp),P.lt,dict(P.vy),P.pe,P.cv; cy=cp=0; best=(-1,); rng=random.Random(1)
    for k in range(tries):
        if time.time()-t0>lim-25: break
        if k: P.e.load(st); P.inp=P.inp[:pre[1]]; P.lt=pre[2]; P.vy=dict(pre[3]); P.pe=pre[4]; P.cv=pre[5]
        ey,ep=P.aimat(a[1]+cy,a[2]+cp,int(a[0])+(0,0,1,-1)[k%4]); ey-=cy; ep-=cp; n0=len(items(P.e)); P.step('A'); P.lt=P.T()
        while len(items(P.e))<=n0 and P.T()-P.lt<4: P.step()
        c=capS(P); w=final(c,rest)[0]; print('  try %d T%d err %.4f %.4f rest of plan scores %.0f'%(k,P.lt,ey,ep,w),'%.0fs'%(time.time()-t0),flush=True)
        if w>best[0]: best=(w,c.tobytes(),list(P.inp),P.lt); P.e.save('/srv/bz/w/%s_%d.State'%(tag,i0+1))
        if w>want: break
        cy+=ey*.9; cp+=ep*.9
        if k>1: cy+=rng.gauss(0,.001); cp+=rng.gauss(0,.001)
    P.e.close(); pickle.dump((best[2],best[3],rest,best[0],best[1]),open('%s_%d.p'%(tag,i0+1),'wb')); return best
if __name__=='__main__':
    tag,i=sys.argv[1],int(sys.argv[2])
    if i==0: r=distinct(pickle.load(open(sys.argv[3],'rb')),int(sys.argv[4])+1)[-1]; plan=list(r[1]); inp=pickle.load(open('s2.inp','rb')); print(desc(r)); go(tag,'/srv/bz/w/s2.State',inp,plan,r[0]-8)
    else: inp,lt,plan,w,_=pickle.load(open('%s_%d.p'%(tag,i),'rb')); print('plan',plan,'was %.0f'%w); go(tag,'/srv/bz/w/%s_%d.State'%(tag,i),inp,plan,w-6,lt,i)
