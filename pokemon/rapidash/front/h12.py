from ph import *
# h12.py tag state kz kA [(yaw,pit),...] : real photos, one smooth zoomed push
tag,st,kz,kA=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); d=D('h12'+tag,st,secs=112); R=[];H=[];V=[]
def cam(): q=np.array(d.c['at'])-d.E; return math.atan2(q[0],q[2]),math.atan2(q[1],math.hypot(q[0],q[2]))
def bell(T,n):
    T=int(round(T)); v=np.zeros(n,int)
    if abs(T)<8: return v
    for m in range(n,0,-1):
        w=np.sin(np.pi*(np.arange(m)+.8)/(m+.6)); c=np.round(np.cumsum(w/w.sum()*T)); u=np.diff(np.r_[0,c]).astype(int)
        if abs(u).min()>=8: v[(n-m)//2:(n-m)//2+m]=u; return v
YA,PA=.406,-.033
YA,PA=eval(sys.argv[6]) if len(sys.argv)>6 else (YA,PA)
while d.k<kz: d.steer(YA,PA,'',mx=75,sl=12,gain=420)
print('zoom at',d.k,'aim %.3f %.3f'%d.aim,'last inputs',d.inp[280:kz]); d.sx=d.sy=0; d.save('ZZ'+tag)
def fire(X,Y,z0=11):
    d.load('ZZ'+tag); d.sx=d.sy=0; n=kA-kz-z0-1; bx,by=bell(X,n),bell(Y,n)
    while d.k<kA:
        j=d.k-kz-z0; o=0<=j<n; d.step('Z',int(bx[j]) if o else 0,int(by[j]) if o else 0)
    a=cam(); d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    return bytes(d.e.rd(0x800B0598,0x3a0)),a,bx,by
def recaim(b): E=struct.unpack('>6f',b[8:32]); return math.atan2(E[3]-E[0],E[5]-E[2]),math.asin((E[4]-E[1])/20)
b,a,_,_=fire(0,0); a0=recaim(b); print('zero cam %.4f %.4f'%a,'photo %.4f %.4f'%a0,flush=True)
gx,gy=-.0003125,.0001875
for y,p in eval(sys.argv[5]):
    X,Y=(y-a0[0])/gx if abs(gx)>1e-6 else 0,(p-a0[1])/gy if abs(gy)>1e-6 else 0; b,a,bx,by=fire(X,Y); R.append(b); H.append(list(d.inp)); V.append((y,p,round(X),round(Y))); print(V[-1],'photo %.4f %.4f'%recaim(b),bx.tolist(),by.tolist(),flush=True)
pickle.dump((V,R,H),open('h12_%s.p'%tag,'wb')); d.e.close()
for v,o in zip(V,prun(R,n=1)): print('SCORE',o['score'],v,o['same'],o['clr'][:5],o['tot'][:5],o['ctr'][:5])
