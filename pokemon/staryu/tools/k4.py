import sys,os
from cs import *
def fut(q,spot,want=(500,650)):
    out=[]
    for f in np.arange(.2,.7,.01):
        c=newblk(3,1.0,1e-4); lat=q['lat']; X.cstep(c,.000375,lat)
        while c.blk+c.m<q['m']: X.cstep(c,.000375,lat)
        x,z=q['s']; n=0; acc=0.; ok=1
        while c.blk+c.m<spot:
            acc+=f; r=acc>=1; acc-=r; X.cstep(c,.001125 if r else .000375,lat); n+=1
            e=rail(c.blk,c.m,lat); d=math.hypot(e[0]-x,e[2]-z)
            if d<500: ok=0;break
            x+=19.8*(e[0]-x)/d; z+=19.8*(e[2]-z)/d
        if ok:
            d=math.hypot(e[0]-x,e[2]-z)
            if want[0]<d<want[1]: out.append((round(float(f),2),n,round(d),round((q['phi']-.06981317*n)%6.2832,2)))
    return out
if __name__=='__main__':
    for t in sys.argv[1:]:
        q=pickle.load(open('P3%s.p'%t,'rb')); print(t,'%.3f'%q['lat'],'rate1 %.2f'%math.degrees(pickle.load(open('D_P3%s.p'%t,'rb'))['rate'].get(1,0)) if os.path.exists('D_P3%s.p'%t) else '','5.0814 (4.2-4.6)',fut(q,5.0814)[::3],'4.9993 (4.75-5.25)',fut(q,4.9993)[::3])
