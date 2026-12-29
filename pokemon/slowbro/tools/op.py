import sys,time,pickle,math; sys.path.insert(0,'/tmp/w/emu'); sys.path.insert(0,'/tmp/w')
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from geo import *
from oracle import *
P0=sv[0x6e40:0x6e40+0x3a0]; O=np.array((60.,-35.))
l,d=E['l'],E['d']
# base unsealed values
e0=struct.unpack('>6f',P0[8:0x20]); D0=[e0[i+3]-e0[i] for i in range(3)]; yaw0=math.atan2(D0[0],D0[2]); pit0=math.asin(D0[1]/20); m0=getpk(P0,0); s0=getpk(P0,2)
from scipy.ndimage import map_coordinates as mc
al8=al
def ok(R,x,z):
    X,Z=x/100+O[0],z/100+O[1]; i,j=int(round((Z-z0)/st)),int(round((X-x0)/st)); return 0<=i<al.shape[0] and 0<=j<al.shape[1] and lab[i,j]==R
LA=lab[int((-41.5-z0)/st),int((41.4-x0)/st)]; LB=lab[int((-22.6-z0)/st),int((56.3-x0)/st)]
def gh(x,z): return float(mc(h,[[(z/100+O[1]-z0)/st],[(x/100+O[0]-x0)/st]],order=1)[0])*100
def eye(q,s,y):
    p=[np.interp(q,c[:,2],c[:,k]) for c in(l,d) for k in(0,1)]; return ((p[0]+(p[2]-p[0])*s-O[0])*100,y,(p[1]+(p[3]-p[1])*s-O[1])*100)
def mk(g):
    q,s,y,mx,mz,my,sx,sz,sy,yaw,pit,mt,stt=g[:13]; sa=g[13]
    ey=eye(q,s,y); at=[ey[0]+20*math.cos(pit)*math.sin(yaw),ey[1]+20*math.sin(pit),ey[2]+20*math.cos(pit)*math.cos(yaw)]
    p=setf(P0,8,*ey,*at)
    p=p[:0x20]+struct.pack('>I5f',(80<<19)|(5<<13)|11,mt,mx,gh(mx,mz),mz,my)+p[0x38:]
    p=p[:0x50]+struct.pack('>I5f',(80<<19)|sa,stt,sx,gh(sx,sz),sz,sy)+p[0x68:]; return p
import os
MODE=os.environ.get('OM','free')
def bank(x,z):
    i,j=int(round((z/100+O[1]-z0)/st)),int(round((x/100+O[0]-x0)/st)); return ty[i,j]==0x7f4c00
def valid(g): return (MODE!='bank' or (bank(g[3],g[4]) and bank(g[6],g[7]))) and 1.8<g[0]<3.2 and 0<=g[1]<=1 and 113<=g[2]<=116.5 and ok(LB,g[3],g[4]) and ok(LA,g[6],g[7]) and 0<=g[11]<=70 and 0<=g[12]<=70
def val(r):
    if r['tot'][0]<=0: return 0,0
    f=r['clr'][0]/r['tot'][0]; px=min(r['clr'][0],768); size=min(1,f)*(200+800*(px-4)/764)
    b=0
    if r['tot'][2]>0 and r['clr'][2]>=4: b=min(1,r['clr'][2]/r['tot'][2])*(200+800*(min(768,r['clr'][2])-4)/764)
    return (r['score'], r['score']*.0+2*size+b-(300 if r['ctr'][0]==0 else 0) if r['score']>4000 else size)
if MODE=='bank':
    W=(ty==0x7f4c00)&(lab==LA); i,j=np.nonzero(W); X=(x0+j*st-O[0])*100; Z=(z0+i*st-O[1])*100; k=np.hypot(X-s0[1],Z-s0[3]).argmin(); s0=(s0[0],X[k],s0[2],Z[k],s0[4])
