# ideal.py seed : three Dittos eating anywhere near the current spot, no closer than 119.6; best smooth score by place, facing and camera
import s3; from s3 import *
s3.SM=1; sd=int(sys.argv[1]); rg=random.Random(sd); n='c00'; f=glob.glob('best/06170_c00_422152.p')[0]; o=pickle.load(open(f,'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0; L,z0=steps(w,o[1],o[2],o[3])
def ev_(z):
    for i in range(3):
        for j in range(i):
            if math.hypot(z.v[i].x-z.v[j].x,z.v[i].z-z.v[j].z)<119.6: return -1
    geo(z); return val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True)[0]
C_=(0,None); t0=time.time(); c=ev_(z0); cur=cpw(z0); best=(c,cpw(cur)); print('start',round(c))
while time.time()-t0<50:
    u=(time.time()-t0)/50; z=cpw(cur); T=25*(1-u)**2+2; s=30*(1-u)+3
    for _ in range(rg.choice([1,1,2,3])):
        v=z.v[rg.randrange(3)]; q=rg.random()
        if q<.6: v.x+=rg.gauss(0,s); v.z+=rg.gauss(0,s)
        elif q<.8: v.yaw=(v.yaw+rg.gauss(0,.5*(1-u)+.05))%(2*math.pi)
        else: v.at=max(58,min(66,v.at+rg.choice([-.6,-.2,.2,.6])))
    if rg.random()<.15:
        a=rg.gauss(0,.2); m=[sum(v.x for v in z.v)/3,sum(v.z for v in z.v)/3]
        for v in z.v: x,y=v.x-m[0],v.z-m[1]; v.x=m[0]+x*math.cos(a)-y*math.sin(a); v.z=m[1]+x*math.sin(a)+y*math.cos(a)
    e=ev_(z)
    if e>c or rg.random()<math.exp((e-c)/T): cur,c=z,e
    if c>best[0]: best=(c,cpw(cur))
z=best[1]; e=z.c.eye; print(sd,round(best[0]),[(round(math.hypot(v.x-e[0],v.z-e[2])),round(math.atan2(v.x-e[0],v.z-e[2]),2),round((v.yaw-math.atan2(v.x-e[0],v.z-e[2]))%6.283,2),round(v.at,1)) for v in z.v])
