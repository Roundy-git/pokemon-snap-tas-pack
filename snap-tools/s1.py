from ub import *; import sys; sys.path.insert(0,'/tmp/w'); 
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from f import bonus
fl=24/math.tan(math.radians(15))
hid=setpk(base,0,y=-3000.)
Pth=[s['eye'] for s in L if 250<=s['f']<=310]
def eye_at(x):
    for a,b in zip(Pth,Pth[1:]):
        if a[0]<=x<=b[0]: k=(x-a[0])/(b[0]-a[0]); return [a[i]+k*(b[i]-a[i]) for i in range(3)]
def aim_px(E,T,px,py):
    """look direction so target T lands at pixel px,py (64x48)"""
    dx,dy,dz=[T[i]-E[i] for i in range(3)]; n=math.sqrt(dx*dx+dy*dy+dz*dz); u=(px-32)/fl; v=(24-py)/fl
    yaw=math.atan2(dx,dz)+math.atan(u); pit=math.asin(dy/n)-math.atan(v)
    for _ in range(12):
        f=(math.cos(pit)*math.sin(yaw),math.sin(pit),math.cos(pit)*math.cos(yaw)); r=(-math.cos(yaw),0,math.sin(yaw)); w=(-math.sin(pit)*math.sin(yaw),math.cos(pit),-math.sin(pit)*math.cos(yaw))
        D=dx*f[0]+dy*f[1]+dz*f[2]; X=(dx*r[0]+dz*r[2])/D; Y=(dx*w[0]+dy*w[1]+dz*w[2])/D
        yaw-=(X-u)*-1*-1 if 0 else (u-X)*-1; pit-=(v-Y)
    return (E[0]+20*f[0],E[1]+20*f[1],E[2]+20*f[2]),(X*fl+32,24-Y*fl)
M2C=(-450,365,160)
if __name__=='__main__':
    t0=time.time(); k=int(sys.argv[1]); ph=[];meta=[]
    xs=[-2128+4*i for i in range(12)][k::2] if len(sys.argv)<3 else [float(sys.argv[2])]
    for x in xs:
        E=eye_at(x)
        for t in range(0,50,2):
            for px in(5,5.5,10,10.5,17,17.5):
                for py in(5,5.5):
                    at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=float(t))); meta.append((x,t,px,py))
    r=prun(ph); pickle.dump((meta,r),open(f'/tmp/w/s1_{k}.p','wb')); print(len(ph),time.time()-t0)
    B=sorted(((bonus(a['clr'][1],a['tot'][1]) if a['tot'][1] else 0,a['clr'][1],a['tot'][1],m,a['clr'][6]) for m,a in zip(meta,r)),reverse=True); print(*B[:14],sep='\n')
