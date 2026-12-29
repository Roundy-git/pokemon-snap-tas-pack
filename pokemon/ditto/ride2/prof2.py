from prof import *
O=np.fromfile('prof.bin',np.float32).reshape(NT,NY,NC_,2); P0=(-880.,820.); d=-.88; K=np.zeros((NT,NY),np.float32); DX=2*HW/NC_
def f(i):
    o=[]
    for j in range(NY):
        e=(P0[0]-D*math.sin(d),1000.+H,P0[1]-D*math.cos(d)); M=[dict(id=132,anim=7,time=round(T[i],1),pose=14,pos=(P0[0],1000.,P0[1]),yaw=(d+2*math.pi*j/NY)%(2*math.pi))]; s,m=compose('cave',1,M,e)
        pt=-.31; r=fast(s,e,at_of(e,d,pt),m); L=0
        for k in range(NC_):
            lo,hi=O[i,j,k]
            if hi>lo:
                x=-HW+(k+.5)*DX; n=12; h=(hi-lo)/n
                for q in range(n): el=lo+(q+.5)*h; f_=math.cos(el)*math.cos(x)*math.cos(pt)+math.sin(el)*math.sin(pt); L+=h*DX*math.cos(el)/f_**3
        o.append(r.tot[0]/L)
    return o
with mp.Pool(4) as pl: K[:]=np.array(pl.map(f,range(NT)))
K.astype(np.float32).tofile('profk.bin'); print(K.min(),K.max(),K[11][::6])
