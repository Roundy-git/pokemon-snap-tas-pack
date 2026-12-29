from bot import *; import json,random
from sl import SP,fl
def topx(E,Q):
    f=[(Q[i]-E[i])/20 for i in range(3)]; n=math.sqrt(sum(c*c for c in f)); f=[c/n for c in f]; h=math.hypot(f[0],f[2])
    r=(-f[2]/h,0,f[0]/h); u=(-f[1]*f[0]/h,h,-f[1]*f[2]/h); d=[SP[i]-E[i] for i in range(3)]; D=sum(a*b for a,b in zip(d,f))
    return 32+fl*sum(a*b for a,b in zip(d,r))/D, 24-fl*sum(a*b for a,b in zip(d,u))/D
class NS:
    """repeat load near_g.st; plan(k)-> dict vi->(x,y); done(k,res)->False to stop; N=vis until target"""
    def __init__(s,plan,done,st='near_g.st',N=14,shoot=False,limit=100):
        s.e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); s.plan=plan; s.done=done; s.k=0; s.ph=None; s.t0=time.time(); s.N=N
        s.wait=0
        def cb(e):
            if e.f==5: e.load(st); s.i=-1; s.P=plan(0); return
            if e.f<6: return
            S=snap(e); q=[q for q in S['p'] if q['id']==143]
            if not q or s.i<0 and not 19.2<q[0]['t']<20.2: return
            q=q[0]
            if s.i<0:
                pass
                s.i=0
            n=round((q['t']-19.4)/.4) if q['t']>=19 else -9
            x,y=s.P.get(n,(0,0)); v=0x20|((x&255)<<16)|((y&255)<<24)
            if n==N:
                s.last=(S['eye'],S['at'],q['t']); res=topx(S['eye'],S['at']); a=(S['eye'],S['at'],q['t']); 
            if shoot and n in(N,N+1): v|=0x80
            e.btn.value=v
            if (n==N and not shoot) or (shoot and n>=N+6):
                if shoot:
                    c=e.w(0x800AE278); s.photos=[e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(4)]; res=a=None
                if done(s.k,res,a) is False or time.time()-s.t0>limit: e.stop(); return
                s.k+=1; s.P=plan(s.k); s.i=-1; e.load(st)
        s.e.run(cb)
if __name__=='__main__':
    T=[{}]+[{4:(x,0)} for x in(7,8,9,10,12,16,-7,-8)]+[{4:(0,y)} for y in(7,8,9,10,12,-7,-8)]+[{4:(8,0),5:(8,0)},{4:(8,0),8:(8,0)},{4:(8,8)},{4:(10,0),5:(7,0)},{5:(8,0)},{13:(8,0)},{14:(8,0)}]
    out=[]
    def done(k,r,a):
        out.append(r); print(T[k],[round(v,4) for v in r],'d',[round(r[i]-out[0][i],4) for i in(0,1)],[round(v,3) for v in a[0]],round(a[2],2),round(time.time()-ns0,1),flush=True)
        return k+1<len(T)
    ns0=time.time(); NS(lambda k:T[k],done)
