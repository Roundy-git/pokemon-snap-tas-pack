# wrfit.py seed secs : find the layout whose picture matches hand-drawn outlines of the WR photo (64x48 masks)
import sys; sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],'x','0.05','0.6','19']; exec(open('/srv/v/ceil2.py').read().split("if __name__=='__main__'")[0].replace('q=AM if i==0 else A','q=AM if i<2 else A'))
from PIL import Image,ImageDraw; from ph import shoot; import ph
PG=[[(20,80),(60,62),(170,80),(290,90),(300,40),(400,50),(440,110),(455,120),(440,280),(380,300),(390,380),(430,400),(430,485),(340,480),(270,440),(200,400),(130,400),(120,370),(170,360),(130,330),(150,270),(60,290),(35,210),(20,150)],
[(445,130),(480,90),(600,80),(710,95),(720,50),(850,55),(890,110),(912,105),(915,190),(885,215),(885,330),(840,360),(835,420),(870,480),(885,560),(850,580),(740,550),(720,520),(640,450),(570,420),(570,350),(600,290),(540,335),(470,320),(465,210),(445,180)],
[(10,590),(30,480),(30,370),(60,350),(130,430),(200,450),(210,490),(280,450),(340,480),(430,490),(470,480),(480,490),(610,440),(660,465),(700,510),(740,555),(765,590),(740,620),(710,690),(370,690),(370,640),(230,590),(130,640),(15,660)]]
M=[]
for q in PG:
    im=Image.new('L',(64*8,48*8)); ImageDraw.Draw(im).polygon([((x-8)/905*512,(y-5)/683*384) for x,y in q],fill=255); M.append(np.asarray(im.resize((64,48),Image.BOX))>127)
class ZB_(C.Structure): _fields_=[('z',C.c_uint16*3072),('hz',C.c_uint8*3072)]
OUT=(ZB_*25)()
def masks(c,s,m):
    r=shoot(s,c['eye'],at_of(c['eye'],*c['v']),m,seg=s['seg'],out=C.byref(OUT)); Z=np.frombuffer(OUT[0].z,np.uint16); o=[]
    for k in range(3): O=np.frombuffer(OUT[1+k].z,np.uint16); B=np.frombuffer(OUT[13+k].z,np.uint16); o.append(((O!=0xfffc)&(O==Z)&(B!=Z)).reshape(48,64))
    return o,r
W_=[1.,1.,1.]
def obj(c,s,m):
    o,r=masks(c,s,m); x=0
    for a,b in zip(o,M):
        i=(a&b).sum(); u=(a|b).sum(); x+=1000*i/max(1,u)
        if a.any(): ya,xa=np.nonzero(a); yb,xb=np.nonzero(b); x-=6*math.hypot(xa.mean()-xb.mean(),ya.mean()-yb.mean())
        else: x-=400
    x-=sum(max(0,98-math.dist(c['p'][i],c['p'][j]))*4 for i,j in((0,1),(0,2),(1,2))); return x,r
AL_=[(a,float(t)) for a in(3,4,5,6,2) for t in T[a]]
def new():
    e=E[rg.integers(len(E))][:3]; y=rg.uniform(0,6.28); d=rg.uniform(280,380); dp=(math.sin(y),math.cos(y)); rt=(-math.cos(y),math.sin(y)); P=lambda u,w:(e[0]+u*rt[0]+w*dp[0],e[2]+u*rt[1]+w*dp[1]); j=lambda s:rg.normal(0,s)
    p=[P(-50+j(12),d+30+j(20)),P(55+j(12),d+j(20)),P(-20+j(20),d-80+j(20))]; t=rg.uniform(.2,1.); ys=[(y+math.pi-t*S_+j(.1))%6.2832,(y+math.pi-t*S_+j(.1))%6.2832,rg.uniform(0,6.283)]
    c=P(0,d-30); return dict(eye=tuple(e),p=p,y=ys,a=[(7,30.),(7,30.),AL_[rg.integers(len(AL_))]],v=angles(e,(c[0],gh(*c)+45+j(8),c[1])))
S_=1 if seed%2 else -1
A=AL_; AM=[(7,float(t)) for t in T[7]]
if __name__=='__main__':
    end=time.time()+secs; Q=[]
    # second mon also eating
    A0=A
    while time.time()<end-per*.6:
        v,c=run(time.time()+per); s,m=build(c); o,r=masks(c,s,m); Q.append((v,c)); print(round(v),[round((a&b).sum()/(a|b).sum(),2) for a,b in zip(o,M)],'score',r.total,'idx',r.idx,'size',r.size,'same',r.same,'clr',list(r.clr)[:3],'tot',list(r.tot)[:3],c['a'],'d',[round(math.dist((c['eye'][0],c['eye'][2]),p)) for p in c['p']],'sep',[round(math.dist(c['p'][i],c['p'][j])) for i,j in((0,1),(0,2),(1,2))],flush=True)
        pickle.dump(Q,open('/srv/v/wrfit_%d.p'%seed,'wb'))
