from pl3 import *
from drv import *
GOOD={}
def pattern(C):
    c1=catch(C,0); c3=catch(C,2)
    if not c1 or not c3 or c1[1]>590 or c3[1]>590: return None
    q=c2(C,max(c3[0]+1,299)); return (c1[0],c3[0],q,c1[1],c3[1]) if q else (c1[0],c3[0],0,c1[1],c3[1])
def ok(p): return p and p[2] and 293<=p[1]<=301 and 46<=p[1]-p[0]<=48 and 3<=p[2]-p[1]<=5 and 299<=p[2]<=304
def pcur(d,g=None):
    S=d.pred(g); return [(d.k+2+j,S[j][0],S[j][2]) for j in range(len(S)) if S[j][3]]
def pa(d,yw,pt): return pcur(d,1700*np.array([math.sin(yw)*math.cos(pt),math.sin(pt),math.cos(yw)*math.cos(pt)]))
