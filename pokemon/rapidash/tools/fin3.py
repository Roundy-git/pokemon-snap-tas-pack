from ph import *
# tidy version: no aim wiggle before the last throw, stick untouched after it, one bell while zoomed
tag=sys.argv[1]; var=int(sys.argv[2]); off_=eval(sys.argv[3]); d=D('f3'+tag,'T4a',secs=170)
V,R,H=pickle.load(open('fin1_b.p','rb')); I=list(H[V.index((-296,16))][0]); kz,kA=424,462
def cam(): q=np.array(d.c['at'])-d.E; return math.atan2(q[0],q[2]),math.atan2(q[1],math.hypot(q[0],q[2]))
def bell(T,n):
    if n%2: n-=1
    w=np.sin(np.pi*(np.arange(n//2)+.5)/(n//2)); v=np.repeat(w/w.sum()/2*T,2); c=np.round(np.cumsum(v)); return np.diff(np.r_[0,c]).astype(int)
if var:
    for i,t in enumerate([(0,0)]*0+[(-17,8 if j>=2 else 0) for j in range(0)]): pass
    I[361:370]=[('R',-17,0),('R',-17,0),('R',0,8),('R',0,8),('R',0,8),('R',0,8),('R',0,0),('R',0,0),('R',0,0)]
print('start k',d.k)
while d.k<372:
    if d.k==370: print('throw aim %.5f %.5f'%d.aim)
    d.step(*I[d.k])
while d.k<kz: d.step('R' if d.k<411 else '',0,0)
d.save('Z3'+tag); print('rapidash',[(p[0],) if 0 else p for p in d.P][:6] if var==9 else ''); 
def fire(X,Y,n=26,z0=11):
    d.load('Z3'+tag); bx,by=bell(X,n),bell(Y,n)
    while d.k<kA:
        j=d.k-kz-z0; o=0<=j<len(bx); d.step('Z',int(bx[j]) if o else 0,int(by[j]) if o else 0)
    a=cam(); d.step('Z A',0,0); d.step('Z A',0,0)
    for i in range(6): d.step('Z',0,0)
    return bytes(d.e.rd(0x800B0598,0x3a0)),a,bx,by
b,a,_,_=fire(0,0); print('still cam %.4f %.4f'%a)
X=0;Y=0
dy=(-3.0592-a[0]+math.pi)%(2*math.pi)-math.pi; X=-dy/.0003125; Y=(.1192-a[1])/.0001875
X=2*round(X/2); Y=2*round(Y/2); print('need',X,Y,flush=True)
V=[];R=[];H=[]
for ox,oy in off_:
    b,a,bx,by=fire(X+ox,Y+oy); V.append((X+ox,Y+oy)); R.append(b); H.append((list(d.inp),d.k)); print(V[-1],'cam %.4f %.4f'%a,abs(bx).max(),by.tolist(),flush=True)
pickle.dump((V,R,H),open('fin3_%s.p'%tag,'wb')); d.e.close()
for v,o in zip(V,prun(R,n=1)): print('SCORE',o['score'],v,o['same'],o['clr'][:5],o['tot'][:5])
