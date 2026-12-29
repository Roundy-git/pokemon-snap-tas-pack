import ctypes as ct,numpy as np,pickle,json,math
L=ct.CDLL('/tmp/m/libtraj.so'); dp=ct.POINTER(ct.c_double)
T=pickle.load(open('/tmp/m/mk1_0.p','rb'))['terrain'][0].astype('f4')+np.array([500,0,4000],'f4'); T=T.reshape(-1,9).copy(); L.setT(T.ctypes.data_as(ct.POINTER(ct.c_float)),len(T)); L.hit.argtypes=[dp,dp,dp,ct.c_double,dp,dp]
def hit(p,v,tg,R=0): a=[np.array(x,'f8') for x in(p,v,tg)]; m=(ct.c_double*1)(); at=(ct.c_double*4)(); r=L.hit(*[x.ctypes.data_as(dp) for x in a],R,m,at); return r,m[0],list(at)
def aims(p,cv,tg,R=100):
    """free arcs from p (cart velocity cv) that reach tg: scan pitch, yaw straight at the target"""
    yaw=math.atan2(tg[0]-p[0],tg[2]-p[2]); out=[]
    for th in np.arange(-1.4,1.5,.02):
        v=[50*math.cos(th)*math.sin(yaw)+cv[0],50*math.sin(th)+cv[1],50*math.cos(th)*math.cos(yaw)+cv[2]]
        r,m,at=hit(p,v,tg,R)
        if r<0: out.append((round(float(th),2),-r))
    return yaw,out
if __name__=='__main__':
    r=hit([-700,5593,-776],[45.7,-20,2],[2457,1090,-585]); print('low arc blocked?',r)
    P=json.load(open('/tmp/m/path.json')); pr=[(p[1],p[3],p[4]) for p in P if p[2]==0]
    for g,tg in(('G1',(2457,1090,-585)),('G1w',(1300,1090,-500)),('G2',(1801,1090,1588)),('G2w',(900,1090,1560))):
        for i in range(0,len(pr)-1,18):
            t,p,c=pr[i]; 
            if t<300: continue
            vy=(pr[i+1][2][1]-c[1])/2*2/2; vz=(pr[i+1][2][2]-c[2])/2
            y,a=aims(c[:3],(0,vy,vz),tg)
            if a: print(g,'T',t,'p%.3f'%p,'eye',[round(q) for q in c[:3]],'yaw %.2f'%y,'pitches',a[0],a[-1],len(a))
