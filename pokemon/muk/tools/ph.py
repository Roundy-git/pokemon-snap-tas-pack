from thr import *
def eyeof(c): return view(c.e)
def want(E,tg): d=[tg[i]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
def panz(c,tgf,n=80,tol=.004,mx=66,btn='Z',hold=0):
    """zoomed pan onto a target with a slew-limited stick; stops when on target"""
    x=y=0; ok=0
    for i in range(n):
        E,yaw,pit=view(c.e); a,b=want(E,tgf(c.T()+2)); ex=-wrap(a-yaw)/.0003125/6; ey=(b-pit)/.0001875/6
        gx=max(-mx,min(mx,ex)); gy=max(-mx,min(mx,ey)); x+=max(-12,min(12,gx-x)); y+=max(-12,min(12,gy-y))
        X,Y=int(round(x)),int(round(y)); c.step(btn,X if abs(X)>=7 else 0,Y if abs(Y)>=7 else 0,raw=True)
        ok=ok+1 if abs(ex*6*.0003125)<tol and abs(ey*6*.0001875)<tol else 0
        if ok>=2+hold: return True
    return False
def baseline(c,S,n):
    """positions of the walkers if nothing else is done"""
    c.load(S); B={}
    for i in range(n):
        c.step(raw=True); 
        for b,q in c.P.items(): B[(b,c.T())]=(q['x'],q['y']+90,q['z'],q['anim'],q['at'])
    c.load(S); return B
