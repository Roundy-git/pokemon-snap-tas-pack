from T import *
ST=int(sys.argv[3]); w=int(sys.argv[1]); J=eval(sys.argv[2])[w::3]; g=G('w%d'%w,112); N='C3_106_175_102'
for n,ty,tp,btn in J:
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; i=0; pr={}; hit={}; il=[]
    while i<n+48:
        E,y,p=aim(g.e)
        if i==n: print('  aim at throw %.3f %.3f'%(y,p)); g.step('R '+btn)
        elif ST<=i<n: px,py=drive(px,py,wr(ty-y),tp-p); g.step('R',px,py)
        else: g.step('R')
        i+=1
        for k in(1,2,3):
            m=mon(g,k)
            d=wr(m['yaw']-(g.T-g.ev[k][0])*math.pi/60); pr.setdefault('d%d'%k,d)
            if k not in hit and abs(wr(d-pr['d%d'%k]))>.2: hit[k]=(i,g.T-g.ev[3][0],round(math.degrees(wr(d-pr['d%d'%k])),1))
            pr[k]=m['yaw']
        if i>n:
            it=items(g.e); il+=[[round(v) for v in it[0]['p']]] if it else []
    print(n,ty,tp,btn,'HIT',hit,'items',il[-24::4],flush=True)
g.e.close()
