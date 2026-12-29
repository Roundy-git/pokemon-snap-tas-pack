import sys; sys.path.insert(0,'/tmp')
import numpy as np, math
exec(open('/tmp/sp.py').read().split('import re')[0])
OFF=np.array([16000,-7000,20000.])
SP=np.array([-65.14,-6.51,-4.2])*100
def load(p):
    n=w(p)&0xffff; pts=w(p+8); pp=w(p+16); sf=w(p+20)
    return dict(n=n,un=f(p+4),dur=f(p+12),P=np.array([[f(pts+12*i+4*j) for j in range(3)] for i in range(n+2)]),pp=[f(pp+4*i) for i in range(n)],sf=[[f(sf+20*i+4*j) for j in range(5)] for i in range(n-1)])
def spd(x,c): v=(((c[0]*x+c[1])*x+c[2])*x+c[3])*x+c[4]; return np.sqrt(np.maximum(v,0))
def table(p,steps):
    """positions (path units) at param k*step"""
    out=[]; X=np.linspace(0,1,4001); C=[]
    for c in p['sf']: v=spd(X,c); C.append(np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*(X[1]))]))
    st=1./p['dur']*.15
    for k in range(steps):
        t=k*st
        if t>1: break
        s=0
        while p['pp'][s+1]<t: s+=1
        u=np.interp((t-p['pp'][s])*p['dur'],C[s],X); a=u*u; b=a*u; o=1-u
        W=(o**3/6,(3*b-6*a+4)/6,(3*(a-b+u)+1)/6,b/6)
        out.append(sum(W[i]*p['P'][s+i] for i in range(4)))
    return np.array(out)
T={n:table(load(q),600)*100+0 for n,q in ((1,0x801175a0),(2,0x80117700),(3,0x8011783c))}
