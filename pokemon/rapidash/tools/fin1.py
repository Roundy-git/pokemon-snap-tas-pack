from ph import *
# smooth zoomed pan: totals X,Y (stick units) over n inputs from kz+z0
tag,V=sys.argv[1],eval(sys.argv[2]); st,kr,kz,kA='Uf2',411,424,462; d=D('f1'+tag,st,secs=110); R=[]; H=[]
def cam(): q=np.array(d.c['at'])-d.E; return math.atan2(q[0],q[2]),math.atan2(q[1],math.hypot(q[0],q[2]))
def bell(T,n):
    w=np.sin(np.pi*(np.arange(n//2)+.5)/(n//2))**1.0; v=np.repeat(w/w.sum()/2*T,2); c=np.round(np.cumsum(v)); u=np.diff(np.r_[0,c]).astype(int); return u
while d.k<kz: d.steer(-3.055,.118,'R' if d.k<kr else '',mx=60)
d.save('Z1'+tag); d.sx=d.sy=0
def fire(X,Y,n=24,z0=12):
    d.load('Z1'+tag); d.sx=d.sy=0; bx,by=bell(X,n),bell(Y,n) 
    by=np.zeros(n,int)
    if Y: m=2 if abs(Y)<40 else 4; by[n//2-1:n//2-1+m]=int(round(Y/m))
    while d.k<kA:
        j=d.k-kz-z0; d.step('Z',int(bx[j]) if 0<=j<n else 0,int(by[j]) if 0<=j<n else 0)
    a=cam(); d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    return bytes(d.e.rd(0x800B0598,0x3a0)),a,bx
for X,Y in V:
    b,a,bx=fire(X,Y); R.append(b); H.append((list(d.inp),d.k)); print(X,Y,'cam %.4f %.4f'%a,bx.tolist()[:12],flush=True)
pickle.dump((V,R,H),open('fin1_%s.p'%tag,'wb')); d.e.close()
for v,o in zip(V,prun(R,n=1)): print(v,o['score'],o['same'],o['clr'][:5],o['tot'][:5])
