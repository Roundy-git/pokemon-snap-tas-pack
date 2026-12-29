import pickle,numpy as np
from sim import *
Z=pickle.load(open('/srv/lp/sc1.p','rb'))
ts=list(range(2,265,8))
def ss(c,t): return (200+800*(min(c,768)-4)/764)*min(1,c/t) if c>=4 and t>0 else 0
S5=[max(ss(Z[m,t][1],Z[m,t][3])+(1000 if ss(Z[m,t][1],Z[m,t][3])>0 and Z[m,t][1]/max(1,Z[m,t][3])>=.6 else -9999) for m in (5.798,)) for t in ts]
T3=dict(zip([6,18,30,42,54,66,78,90,102,114,126,138,150,162,174,186,198,210,222,234,246,258],[50,75,105,120,150,175,235,235,235,240,220,215,220,235,235,205,180,130,110,85,60,50]))
T4=dict(zip([6,18,30,42,54,66,78,90,102,114,126,138,150,162,174,186,198,210,222,234,246,258],[20,65,85,125,160,195,245,245,250,245,235,230,240,240,245,210,170,115,95,70,45,30]))
f=lambda D,t: 0 if t<3 or t>262 else np.interp(t,list(D),list(D.values()))
s5=lambda t: -9999 if t<3 or t>262 else np.interp(t,ts,S5)
def segs(ro,k): 
    out=[];v=None
    for b,st,ls,mt,c in ro:
        if b!=k: continue
        if st=='vis': out.append([ls,ls+530])
        else: out.append([ls+c+1,ls+c+531])
    r=[]
    for a in out:
        if not r or abs(a[0]-r[-1][0])>8: r.append(a)
    return r
def tt(sg,T):
    for a,b in sg:
        if a<=T<b: return (T-a)/2
    return -1
def best(ro,e5,lo,hi):
    g={k:segs(ro,k) for k in(3,4,5)}; o=[]
    for T in range(e5+lo,e5+hi,2):
        t5,t3,t4=(tt(g[k],T) for k in(5,3,4)); o.append((2*s5(t5)+f(T3,t3)+f(T4,t4),T-e5,t5,t3,t4))
    return o
