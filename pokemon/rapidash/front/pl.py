from rl import *; import numpy as np, rs2
from multiprocessing import Pool
T=pickle.load(open('h2.p','rb')); PT=rs2.PATH
def cons(l,yw,pt):
    k,E,PV=l[:3]; g=1700*np.array([math.sin(yw)*math.cos(pt),math.sin(pt),math.cos(yw)*math.cos(pt)])+np.array([0,100.,0]); v=50*g/np.linalg.norm(g)+PV; S=simthrow(E+.5*v,v,1,250); return [(k+2+j,S[j][0],S[j][2]) for j in range(len(S)) if S[j][3]]
def catch(C,i,lo=0,hi=999):
    # first contact within 600 of runner i while it runs along its path (index = step-4)
    for s,x,z in C:
        if lo<=s<=hi:
            q=PT[i][min(max(s-4,0),len(PT[i])-1)]
            if math.hypot(q[0]-x,q[2]-z)<600: return s,round(math.hypot(q[0]-x,q[2]-z))
    return None
def f(a):
    st,k,yw,pt=a; l=next(l for l in T[st] if l[0]==k); return a,cons(l,yw,pt)
if __name__=='__main__':
    st=sys.argv[1]; J=[(st,k,y,p) for k in range(185,250,4) for y in np.arange(-3.1,3.1,.1) for p in np.arange(-.7,1.2,.07)]
    R=Pool(4).map(f,J,chunksize=50); G=[]
    for a,C in R:
        c1=catch(C,0); c3=catch(C,2,0,296)
        if c1 and 247<=c1[0]<=253 and not c3 and c1[1]<570: G.append((a[1:],c1,[tuple(int(v) for v in c) for c in C[:5]]))
    print('A3 options',len(G)); [print(tuple(round(float(v),2) for v in g[0]),*g[1:]) for g in G[::max(1,len(G)//25)]]
