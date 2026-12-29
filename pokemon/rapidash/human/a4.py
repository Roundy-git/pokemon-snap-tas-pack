from hm import *
tag=sys.argv[1]; h=H('a4'+tag); T=time.time(); p=dict(HD,y1=66,k1=9)
h.load()
while h.k<9: h.step('',0,66 if h.k<7 else 0)
h.step('A'); h.step('A'); by=.88
while h.k<149:
    if h.k>50 and h.k%6==0 or h.k>145:
        u=[v for v in h.run() if v[0]==P2]; c=cart(h.e)['eye']; by=math.atan2(u[0][2]-c[0],u[0][3]-c[2])
    h.to(by,.06,'R' if h.k<80 else '')
h.step('A'); h.step('A'); h.e.save(W_+'a4%s.State'%tag); ev0=list(h.ev); l0=dict(h.last); R=[]
for k3,yw,k4,y4,p4 in eval(sys.argv[2]):
    h.e.load(W_+'a4%s.State'%tag); h.k=151; h.ev=list(ev0); h.last=dict(l0); h.sx=h.sy=0
    while h.k<k3:
        h.to(yw,-.2 if h.k<k3-20 else -.7,'',mx=70)
    a=aimof(h); h.step('A',0,-70); h.step('A',0,-70)
    while h.k<k4: h.to(y4,p4,'',mx=70)
    b=aimof(h); h.step('A'); h.step('A')
    while h.k<314: h.step('')
    f=lambda o:[v[0] for v in h.ev if v[1]==o and v[2]==5 and v[0]>200]; R.append((k3,yw,round(a[0],3),round(a[1],3),k4,round(b[0],2),round(b[1],2),f(P1),f(P3))); print(*R[-1],[v[0] for v in ev0 if v[1]==P2][-2:],flush=True)
    if time.time()-T>70: break
h.e.close()
