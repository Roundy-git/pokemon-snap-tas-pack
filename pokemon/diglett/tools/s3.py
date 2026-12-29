from q4 import *
X=5449; pre,v2,R=pickle.load(open('/srv/bz/nA20_5449.pk','rb')); s2='/srv/bz/w/nA20_5449.State'; e=Gm('s3',secs=85); O={}
print('v2',dec(v2))
def mk(z,s,yi=3):
    xs=[-6]*22; ys=[0]*22
    for i in range(z): xs[2+i]=0
    for i in range(s): xs[2+z+i]=-7
    ys[yi]=8; b,x0,y0=dec(v2); return [(x-x0,y-y0) for x,y in zip(xs,ys)]
for z,s in((7,4),(7,3),(7,5)):
    c=mk(z,s); p=shoot(e,s2,v2,23,c); E,y,pt=info(p); O[z,s]=(c,p); print(z,s,d2(p),round(y,5),round(pt,5),flush=True)
pickle.dump((pre,v2,O),open('s3.pk','wb')); e.close()
