from T import *
import time
w=int(sys.argv[1]); J=eval(sys.argv[2])[w::3]; g=G('w%d'%w,115); N=sys.argv[3]; lim=float(sys.argv[4]); t0=time.time()
for n,ty,tp,btn in J:
    if time.time()-t0>lim: print('left',n,ty,tp); break
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; i=0; hit={}; aa=None; mn=1e9
    while i<n+68:
        if i<=n: E,y,p=aim(g.e)
        if i==n: aa=(round(y,3),round(p,3)); g.step('R '+btn)
        elif i<n: px,py=drive(px,py,wr(ty-y),tp-p,cap=80); g.step('R',px,py)
        else: g.step('R')
        i+=1
        if i>n+24:
            it=items(g.e); m1=mon(g,1)
            if it and 2 in hit: mn=min(mn,math.dist(it[0]['p'],(m1['x'],m1['y']+133,m1['z'])))
            for k in(1,2,3):
                m=mon(g,k); d=wr(m['yaw']-(g.T-g.ev[k][0])*math.pi/60)
                if k not in hit and abs(d)>.15: hit[k]=g.T-g.ev[3][0]
    print(n,ty,tp,btn,aa,'HIT',hit,'near1 %.0f'%mn,'***' if 1 in hit and 2 in hit else '',flush=True)
g.e.close()
