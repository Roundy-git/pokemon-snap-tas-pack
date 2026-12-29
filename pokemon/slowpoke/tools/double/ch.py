from t1 import *
import random
class Bot:
    """closed loop helper: aim() with smooth stick, throw, wait; logs every input"""
    def __init__(b,tag,src,log=None,secs=110): 
        b.e=Biz(tag,secs=secs); b.e.step(); b.load(src,log or [])
    def load(b,src,log): b.e.load('/srv/bz/w/'+src); b.e.c={}; b.e.log=list(log); b.x=b.y=0.
    def save(b,n): b.e.save('/srv/bz/w/%s.State'%n); pickle.dump((list(b.e.log),b.x,b.y),open('/srv/bz/s/%s.log'%n,'wb'))
    def step(b,bt='',wx=0,wy=0,sl=6):
        b.x+=max(-sl,min(sl,wx-b.x)); b.y+=max(-sl,min(sl,wy-b.y)); b.e.step(bt,int(round(b.x)) if abs(b.x)>=7 else 0,int(round(b.y)) if abs(b.y)>=7 else 0)
    def st(b): s=st(b.e); s['m']=s['k']+s['p']; s['G']=[s['E'][i]+s['W'][i] for i in range(3)]; return s
    def press(b,bt,n=3): [b.step(bt) for _ in range(n)]
    def wait(b,n): [b.step() for _ in range(n)]
    def slow(b,s,lo):
        """slowpoke nearest global point lo (x,z)"""
        q=[(math.hypot(p['P'][0]+s['W'][0]-lo[0],p['P'][2]+s['W'][2]-lo[1]),p) for p in pokes(b.e,(79,80))]
        if not q: return None
        p=min(q,key=lambda t:t[0])[1]; return dict(id=p['id'],x=p['P'][0]+s['W'][0],z=p['P'][2]+s['W'][2],yaw=p['Y'],k=p['ud'][32],t=p['t'])
    def aim(b,T,tol=.015,nmax=160,fine=(0,0)):
        """aim so that the first landing is at T; returns True once held within tol"""
        for i in range(nmax):
            s=b.st(); w=solve(b.e,s,T); cy,cp=cur(b.e,s['E']); up=w[1] if w[1] is not None else .75
            ey,ep=wrap(w[0]+fine[0]-cy),up+fine[1]-cp
            if abs(ey)<tol and abs(ep)<tol: return True,s,w
            wx=max(-60,min(60,-ey*110)); wy=max(-60,min(60,ep*110)); wx+=math.copysign(12,wx) if abs(ey)>.01 else 0; wy+=math.copysign(8,wy) if abs(ep)>.01 else 0
            b.step('',wx,wy)
        return False,s,w
    def apples(b,s): return [[round(i[1][j]+s['W'][j]) for j in(0,2)] for i in items(b.e)]
