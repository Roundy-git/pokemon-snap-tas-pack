from cs import *
import A
L=pickle.load(open('p2t.p','rb')); l=L[0]; s0=l[7]; phi0=l[9]; m0=l[1]-4
spd=[]  # speed per step at zoom, undashed: integrate m by formula from sl log animSpeed approx using CC
def run(f,spot,lat=.5,seed=0):
    c=newblk(4,0.0,0); c.ev[0]=c.ev[1]=-1; X.cstep(c,0,lat)
    # advance to m0
    c=newblk(3,1.0,1e-4); X.cstep(c,.000375,lat)
    while c.m<m0: X.cstep(c,.000375,lat)
    x,z=s0[0],s0[2]; n=0; acc=0.
    while c.blk+c.m<spot:
        acc+=f; r=acc>=1; acc-=r; X.cstep(c,.001125 if r else .000375,lat); n+=1
        e=rail(c.blk,c.m,lat); d=math.hypot(e[0]-x,e[2]-z)
        if d<500: return n,0,c.blk+c.m,0,0
        x+=19.8*(e[0]-x)/d; z+=19.8*(e[2]-z)/d
        if n>1500: return None
    d=math.hypot(e[0]-x,e[2]-z); return n,d,c.blk+c.m,math.atan2(x-e[0],z-e[2])%6.2832,(phi0-.06981317*n)%6.2832
for sp in (4.6523,4.7559,4.9993,5.0814,5.1229,5.1605):
    for f_ in np.arange(.2,.9,.04):
        r=run(f_,sp)
        if r and r[1]>480 and r[1]<1000: print(sp,'f%.2f n%d d%.0f az%.2f phi%.2f'%(f_,r[0],r[1],r[3],r[4]))
