from fs import *
import time,random
# smooth fixed-profile camera: aim ramp -> throw -> one push to the photo view -> zoom -> one small push
w=int(sys.argv[1]); N=sys.argv[2]; TG=sys.argv[3]; sd=float(sys.argv[4]); g=G('w%d'%w,117); t0=time.time(); R=random.Random(w+int(time.time())%1000*3)
def ramp(n,pk,up=6,dn=6):   # trapezoid, n steps
    return [pk*min(1,(i+1)/up,(n-i)/dn) for i in range(n)]
inpB=pickle.load(open('shots/BEST5310.p','rb'))[1]['inp']
def go(c):
    """c: before throw identical shape; yaw/pitch pushes as numbers"""
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); S=[]
    a1x,a1y=c['A']; X=[0]*20+ramp(26,a1x)+[0]*17; Y=[0]*20+ramp(42,a1y,6,10)+[0]*1
    m=c['m']; X+= [0]*3+ramp(m,c['X'],8,8); Y+=[0]*3+ramp(m,c['Y'],8,8)
    X+=[0]*(132-len(X)); Y+=[0]*(132-len(Y)); X+=[0]*9+ramp(9,c['zx'],3,3); Y+=[0]*9+ramp(9,c['zy'],3,3); X+=[0]*(151-len(X)); Y+=[0]*(151-len(Y)); hit=None
    for i in range(151):
        b='R'+(' A' if i==63 else '')+(' Z' if i>=132 else ''); x=int(round(X[i])); y=int(round(Y[i])); x=0 if i==63 else x; y=0 if i==63 else y
        if i==63: thr=aim(g.e)[1:]
        if i==132: za=aim(g.e)[1:]
        if i==141: zb=view(g.e)[1:]
        g.step(b,x if abs(x)>5 or x==0 else 0,y if abs(y)>5 or y==0 else 0)
    T0=g.T
    g.step('Z A R'); g.step('Z A R')
    for _ in range(6): g.step('Z R')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); r=dict(b=b,k3=T0-g.ev[3][0],thr=thr,za=za,zb=zb,inp=list(g.inp),T=T0,c=c)
    m=min(range(3),key=lambda i:(lambda d:min(d,59-d))(abs(oracle.getpk(b,i)[0]-(.8*(r['k3']-1+K23)%59)))); L_=[b[0x20+24*i:0x38+24*i] for i in range(3)]; r['b']=b[:0x20]+L_[m]+b''.join(L_[i] for i in range(3) if i!=m)+b[0x68:]
    r['spin']=((oracle.getpk(r['b'],0)[4]-(r['k3']-1+K23)*math.pi/60)%(2*math.pi))*30/math.pi
    return r
if __name__=='__main__':
    TY,TP=eval(sys.argv[5])[w]; A=[(-60,60),(-64,60),(-68,60)][w]; c=dict(A=A,X=8.,Y=-26.,m=[30,34,38][w],zx=[-9,-11,-9][w],zy=9)
    J=np.diag([-22*.00031,22*.0003]); pv=None; seen=set(); L=[]
    while time.time()-t0<92:
        r=go(c); v=np.array(rec_view(r['b'])[1:]); e=np.array([wr(TY-v[0]),TP-v[1]]); O=oracle.prun([r['b']],n=1)[0]
        print(w,'X %.2f Y %.2f zx %d zy %d'%(c['X'],c['Y'],c['zx'],c['zy']),'thr %.3f %.3f'%r['thr'],'view %.4f %.4f'%tuple(v),'spin %.1f'%r['spin'],O['score'],O['same'],O['clr'][:3],flush=True)
        L.append((c,r,O)); 
        if O['score']>=5290: pickle.dump((c,r,O,N),open('shots/S%d_%d_%s.p'%(O['score'],w,TG+str(len(L))),'wb'))
        u=np.array([c['X'],c['Y']])
        if pv is not None and np.abs(u-pv[0]).max()>.2:
            for a in(0,1):
                if abs(u[a]-pv[0][a])>.3:
                    j=(v[a]-pv[1][a])/(u[a]-pv[0][a])
                    if abs(j)>.001: J[a,a]=j
        pv=(u,v); d=np.clip(e/np.diag(J),-6,6); c=dict(c); key=None
        if np.abs(e).max()<.004: # fine: zoomed push and jitter
            c['zx']=c['zx']-R.choice((-1,0,1)) - int(np.sign(e[0]))*(abs(e[0])>.0012); c['zy']+=R.choice((-1,0,1))+int(np.sign(e[1]))*(abs(e[1])>.0008); d*=.6
        c['X']+=float(d[0]); c['Y']+=float(d[1])
g.e.close()
