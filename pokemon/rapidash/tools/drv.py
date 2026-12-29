from rl import *; import numpy as np, os
W_='/srv/bz/w/'
class D:
    def __init__(s,tag,state='S0',secs=300):
        s.e=Biz(tag,secs=secs); s.tag=tag; s.e.step(); s.k=0; s.inp=[]; s.sx=s.sy=0.; s.ev=[]; s.last={}; s.load(state); 
    def save(s,n): p=W_+n+'.State'; s.e.save(p); os.system('chmod a+r '+p); pickle.dump((s.k,s.inp,s.sx,s.sy,s.ev),open('/tmp/r/%s.k'%n,'wb'))
    def load(s,n):
        s.e.load(W_+n+'.State'); s.last={}
        if os.path.exists('/tmp/r/%s.k'%n): s.k,s.inp,s.sx,s.sy,s.ev=pickle.load(open('/tmp/r/%s.k'%n,'rb'))
        else: s.k,s.inp,s.sx,s.sy,s.ev=0,[],0.,0.,[]
        s.look()
    def look(s):
        e=s.e; s.O=off(e); s.c=cart(e); s.P=pokes(e); s.I=items(e); s.E=np.array(s.c['eye'])
        g=np.array([e.rf(0x80382C1C+4*i)+s.O[i] for i in range(3)])-s.E; s.aim=(math.atan2(g[0],g[2]),math.atan2(g[1],math.hypot(g[0],g[2]))); s.g=g
        s.PV=np.array([e.rf(0x80382CA0+4*i) for i in range(3)])
        r=sorted([p for p in s.P if p['beh']==1],key=lambda p:p['o']); s.R=r
        for i,p in enumerate(s.P):
            a=hex(p['anim'])[-4:]; 
            if s.last.get(p['o'])!=a: s.ev.append((s.k,p['o']&0xfffff,a,round(p['x']),round(p['z']))); s.last[p['o']]=a
    def step(s,b='',x=None,y=None):
        if x is not None: s.sx,s.sy=x,y
        x=int(s.sx) if abs(s.sx)>=6 else 0; y=int(s.sy) if abs(s.sy)>=6 else 0
        s.e.step(b,x,y); s.inp.append((b,x,y)); s.k+=1; s.look()
    def vel(s,g=None,PV=None):
        g=(s.g if g is None else g)+np.array([0,100.,0]); return 50*g/np.linalg.norm(g)+(s.PV if PV is None else PV)
    def pred(s,g=None,apple=1): v=s.vel(g); return simthrow(s.E+.5*v,v,apple,250)
    def contacts(s,S): return [(s.k+2+j,S[j][:3].round()) for j in range(len(S)) if S[j][3]]
    def steer(s,yaw,pit,b='',mx=60,sl=10,gain=170):
        dy=(yaw-s.aim[0]+math.pi)%(2*math.pi)-math.pi; dp=pit-s.aim[1]
        wx=max(-mx,min(mx,-dy*gain)); wy=max(-mx,min(mx,dp*gain))
        if abs(dy)<.008: wx=0
        elif abs(wx)<17: wx=math.copysign(17,wx)
        if abs(dp)<.008: wy=0
        elif abs(wy)<8: wy=math.copysign(8,wy)
        s.sx=wx if abs(wx)<=17 and abs(s.sx)<=17+sl else s.sx+max(-sl,min(sl,wx-s.sx)); s.sy=wy if abs(wy)<=12 and abs(s.sy)<=12+sl else s.sy+max(-sl,min(sl,wy-s.sy)); s.step(b); return dy,dp
    def info(s):
        nm={0x2da0:'idle',0x22e0:'run',0x3810:'REAR',0x53e0:'shake',0x6930:'kick',0x18f0:'walk'}
        return 'k%d p%.3f lat%.2f eye %s aim %.2f %.2f | '%(s.k,s.c['blk']+s.c['p'],s.c['lat'],s.E.round().astype(int).tolist(),*s.aim)+' '.join('%x:%s%d(%d,%d)d%d'%(q['o']&0xfffff,nm.get(q['anim']&0xffff,'?'),q['at'],q['x'],q['z'],q['pp']) for q in s.P if q['beh']==1)
def solve(d,x,z,yaw0=None,lo=-.35,hi=.75,k0=0,high=False):
    """aim (yaw,pit) whose first ground contact is nearest (x,z) from the present cart spot; returns yaw,pit,contacts"""
    best=None; E=d.E; yaw=math.atan2(x-E[0],z-E[2]); 
    def con(yw,pt):
        g=1700*np.array([math.sin(yw)*math.cos(pt),math.sin(pt),math.cos(yw)*math.cos(pt)]); S=d.pred(g); C=d.contacts(S); return C
    D=math.hypot(x-E[0],z-E[2])
    for it in range(3):
        c=[]
        for pt in np.arange(lo,hi,.02):
            C=con(yaw,pt)
            if C: c.append((abs(math.hypot(C[0][1][0]-E[0],C[0][1][2]-E[2])-D),pt,C))
        c.sort(key=lambda q:q[0]); c=[q for q in c if q[0]<c[0][0]+25]; pt=(max if high else min)(q[1] for q in c); C=con(yaw,pt); p=C[0][1]
        yaw+=math.atan2(x-E[0],z-E[2])-math.atan2(p[0]-E[0],p[2]-E[2])
    return yaw,pt,con(yaw,pt)
def throw(d,x,z,Tc,b='',mx=60,item='A',tol=.03,late=25,verbose=1,run='R',high=False):
    """steer and throw so the first contact is near (x,z) at step Tc"""
    while True:
        yw,pt,C=solve(d,x,z,high=high); w=C[0][0]
        dy=(yw-d.aim[0]+math.pi)%(2*math.pi)-math.pi; dp=pt-d.aim[1]
        if d.k-getattr(d,'lt',-99)>=47 and w>=Tc and abs(dy)<tol and abs(dp)<tol:
            C=d.contacts(d.pred()); d.sx*=.5; d.sy*=.5; d.step((item+' '+run).strip()); 
            if verbose: print('  throw k%d'%(d.k-1),'aim %.2f %.2f'%d.aim,'contacts',[(int(a),p.astype(int).tolist()) for a,p in C[:4]],flush=True)
            d.step((item+' '+run).strip()); d.lt=d.k-2; return C
        if w>Tc+late: print('  late',w,Tc,dy,dp); return None
        (os.environ.get('DBG') and d.k%6==0) and print(d.k,w,'aim %.2f %.2f want %.2f %.2f'%(*d.aim,yw,pt),d.E.round(),flush=True)
        d.steer(yw,pt,run,mx=mx,gain=400)
def traj(d,yw,pt): return d.pred(1700*np.array([math.sin(yw)*math.cos(pt),math.sin(pt),math.cos(yw)*math.cos(pt)]))
def solve_hit(d,P):
    P=np.array(P,float)+[0,140,0]; E=d.E; yaw=math.atan2(P[0]-E[0],P[2]-E[2])
    for it in range(3):
        c=[]
        for pt in np.arange(-.3,.5,.015):
            S=traj(d,yaw,pt); r=np.linalg.norm(S[:,:3]-P,axis=1); g=np.nonzero(S[:,3])[0]; m=g[0] if len(g) else len(S); j=r[:m+1].argmin(); c.append((r[j],pt,j,S))
        q=min(c,key=lambda v:v[0]); D=q[3][q[2]]; e=math.atan2(P[0]-E[0],P[2]-E[2])-math.atan2(D[0]-E[0],D[2]-E[2]); yaw+=e
        if abs(e)<.002: break
    return yaw,q[1],q[0],d.k+2+q[2]
def hit(d,obj,Tmin=0,run='R',mx=60,item='A',tol=.02,late=60):
    k0=d.k
    while d.k<k0+late:
        p=[q for q in d.P if q['o']&0xfffff==obj][0]; yw,pt,r,w=solve_hit(d,(p['x'],p['y'],p['z']))
        dy=(yw-d.aim[0]+math.pi)%(2*math.pi)-math.pi; dp=pt-d.aim[1]
        if d.k-getattr(d,'lt',-99)>=47 and w>=Tmin and abs(dy)<tol and abs(dp)<tol:
            print('  hit throw k%d'%d.k,'aim %.2f %.2f'%d.aim,'closest %.0f at %d'%(r,w),flush=True); d.sx*=.5; d.sy*=.5; d.step((item+' '+run).strip()); d.step((item+' '+run).strip()); d.lt=d.k-2; return w
        (os.environ.get('DBG') and d.k%6==0) and print(d.k,w,'aim %.2f %.2f want %.2f %.2f'%(*d.aim,yw,pt),d.E.round(),flush=True)
        d.steer(yw,pt,run,mx=mx,gain=400)
    print('  no hit throw'); return None
