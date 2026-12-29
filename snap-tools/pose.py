from s1 import *; import numpy as np; from scipy.optimize import least_squares
ph,_=pickle.load(open('/tmp/w/tri.p','rb'))
def cam(p): return np.array(struct.unpack('>3f',p[8:20])),np.array(struct.unpack('>3f',p[20:32]))
def proj(E,at,X):
    f=at-E; f=f/np.linalg.norm(f); r=np.cross(f,(0,1,0)); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.array(X)-E; z=d@f; F=106/math.tan(math.radians(15))
    return np.array([142+F*(d@r)/z,106-F*(d@u)/z])
C=[(0,38.5,87.5),(1,87,101.5),(2,52,95.5),(3,8.5,91.5)]; Fl=[(0,35.5,13),(1,103,36.5),(2,44.5,21.5)]
def tri(L,x0): 
    s=least_squares(lambda X:np.concatenate([proj(*cam(ph[i]),X)-(a,b) for i,a,b in L]),x0); print('3D',s.x.round(1),'resid',s.fun.round(1)); return s.x
Cx=tri(C,(-1800,300,600)); Fx=tri(Fl,(-500,350,-1500))
def at(E,y,p): return E+20*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)])
def r(v):
    E=np.array(eye_at(v[0])); A=at(E,v[1],v[2]); return np.concatenate([proj(E,A,Cx)-(55.1,82.2),proj(E,A,Fx)-(52.4,14.4)])
E0,A0=cam(base); d=A0-E0
s=least_squares(r,(-2112,math.atan2(d[0],d[2]),math.asin(d[1]/20)),x_scale=(5,.05,.05)); print('WR cart x %.1f yaw %.4f pitch %.4f'%tuple(s.x),'resid',s.fun.round(1),'roundy',E0[0],math.atan2(d[0],d[2]),math.asin(d[1]/20))
# check: Roundy's own
pickle.dump(s.x,open('/tmp/w/wrcam.p','wb'))
