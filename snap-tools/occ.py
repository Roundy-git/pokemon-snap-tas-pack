from s1 import *; from hm import ground; import numpy as np
E=struct.unpack('>3f',base[8:20]); at=struct.unpack('>3f',base[20:32]); f=np.array(at)-E; f/=np.linalg.norm(f)
r=np.cross(f,(0,1,0)); r/=np.linalg.norm(r); u=np.cross(r,f)
(a,z),=prun([base],dump=True); Z=np.frombuffer(z,'>u2').reshape(26,48,64); cur=Z[1];P=Z[2:14]
def dec(v):
    v=int(v)>>2; e=v>>11; m=v&0x7ff
    sh=[6,5,4,3,2,1,0,0][e]; add=[0,0x20000,0x30000,0x38000,0x3c000,0x3e000,0x3f000,0x3f800][e]
    return ((m<<sh)+add)/8
vd=lambda p:float(np.dot(np.array(p)-E,f))
d0=np.median([dec(v) for v in P[0][P[0]!=0xfffc]]); d1=np.median([dec(v) for v in P[1][P[1]!=0xfffc]]); d6=np.median([dec(v) for v in P[6][P[6]!=0xfffc]])
w0=vd((-1888.5,310,736.2)); w1=vd((-450,365,160)); w6=vd((3440,410,-870))
B=(d0-d1)/(1/w0-1/w1); A=d0-B/w0; print('fit check M3: predicted',round(B/(d6-A)),'true',round(w6))
def where(y,x):
    w=B/(dec(cur[y,x])-A); return w,np.array(E)+w*(f+r*((x+.5-32)/fl)+u*((24-y-.5)/fl))
for i,n in((1,'M2'),(6,'M3')):
    print(n,'depth',round([0,w1,0,0,0,0,w6][i]))
    ys,xs=np.nonzero(P[i]!=0xfffc)
    for y,x in zip(ys,xs):
        w,p=where(y,x)
        if cur[y,x]!=P[i][y,x]: g=ground(p[0],p[2]); print('  hidden px',x,y,'blocker at',[round(v) for v in p],'dist',round(w),'above ground',round(p[1]-g[0]) if g else None)
print('M2 ground y',ground(-450,160)); 
# terrain profile along the sight line eye->M2
for k in range(0,21): 
    t=k/20; x,zq=E[0]+t*(-450-E[0]),E[2]+t*(160-E[2]); y0=E[1]+t*(323-E[1]); y1=E[1]+t*(407-E[1]); g=ground(x,zq); print(round(x),round(zq),'ground',g and round(g[0]),'sight feet/head',round(y0),round(y1))
