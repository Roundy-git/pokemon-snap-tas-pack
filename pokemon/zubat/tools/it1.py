from zb import *
O=pickle.load(open('g965.p','rb')); 
L.items.argtypes=[dp,dp,ct.c_int,dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_int)]; L.seteye.argtypes=[dp,dp,ct.c_int]
def sete(q,v=3.3,n=130):
    # eye path before photo (straight along rail at v units/step), bob w=1.5deg; assume bob phase from off and rising/falling sign +
    E=eye(q); r=RAIL[:,1:]; Y=[]; z0=E[2]; b0=math.asin(max(-1,min(1,(q[4]-100)/40)))
    if q[4]<100 and BS<0: b0=-math.pi-b0
    for t in range(n): z=z0-v*t; x=np.interp(z,r[:,2],r[:,0]); y=np.interp(z,r[:,2],r[:,1]); Y.append([x,y+100+40*math.sin(b0-math.radians(1.5*t)),z])
    Y=np.array(Y); V=np.zeros_like(Y); V[:,2]=v; L.seteye(Y.ctypes.data_as(dp),V.ctypes.data_as(dp),n); return Y
BS=1
def items(q,th): th=np.array(th,'f8'); d=np.zeros(3); h=(ct.c_int*3)(); f=(ct.c_int*3)(); qq=np.array(q[:3],'f8').copy(); n=L.items(qq.ctypes.data_as(dp),th.ctypes.data_as(dp),len(th),d.ctypes.data_as(dp),h,f); return n,d,list(h),list(f)
if __name__=='__main__':
    for BS in (1,-1):
        q=O[(9.,65.)][0][3]; Y=sete(q); print('photo',q.round(2))
        for t in (30,20,15,10,0): print(t,[zpos(i,q[i]-t).round().tolist()[:3] for i in range(3)],'eye',Y[t].round().tolist())
        R=[]; rng=np.random.default_rng(1)
        for k in range(200000):
            t=int(rng.integers(20,125)); y=rng.uniform(-.5,.5); p=rng.uniform(-.3,1.2); r=items(q,[[t,y,p,0]])
            if r[0]: R.append((t,y,p,*r))
        print(len(R),'hits'); from collections import Counter
        print(Counter(tuple(min(x,2) for x in r[5]) for r in R).most_common(12))
        G=[r for r in R if r[5][0] and r[5][2] and r[4][1]<15]; G.sort(key=lambda r:abs(r[4][0]-109)+abs(r[4][2]-76)); 
        for r in G[:8]: print(r[0],round(r[1],3),round(r[2],3),r[4].round().tolist(),r[5],r[6])
