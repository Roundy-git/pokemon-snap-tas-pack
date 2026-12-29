from ren import ren; from s1 import *; from hm import ground; import numpy as np, random; from PIL import Image,ImageFilter
random.seed(int(sys.argv[1])); t0=time.time()
W=Image.open('/tmp/yt/maxresdefault.jpg').convert('RGB').crop((120,9,1161,720)); W=W.resize((284,round(711/781*212)),Image.LANCZOS); H=W.size[1]
bl=lambda im:np.asarray(im.filter(ImageFilter.GaussianBlur(1.5))).astype(float)[4:H-4,4:-4]
T=bl(W); T=(T-T.mean((0,1)))/T.std()
def mk(g):
    x,y,p,X,Z,Y,b=g; E=eye_at(x); at=[E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y)]
    return setpk(setf(base,8,*E,*at),0,X,ground(X,Z)[0],Z,Y,t=b)
def loss(im): a=bl(im.crop((265,101,549,313)).crop((0,0,284,H))); a=(a-a.mean((0,1)))/a.std(); return float(((a-T)**2).mean())
f='/tmp/w/reg.p'; A=pickle.load(open(f,'rb')) if os.path.exists(f) else []
c=pickle.load(open('/tmp/w/wrcam.p','rb')); S=(.6,.004,.004,3,3,.12,1)
if not A: G=[(c[0]+random.gauss(0,1.5),c[1]+random.gauss(0,.006),c[2]+random.gauss(0,.006),random.gauss(-1887,8),random.gauss(733,8),random.uniform(4.2,5.6),random.choice([34,36,38,40,42,109,112,115])) for _ in range(48)]
while time.time()-t0<float(sys.argv[2]):
    if A:
        A.sort(key=lambda a:a[0]); top=A[:8]; G=[]
        for i in range(48):
            a,b=random.choice(top)[1],random.choice(top)[1]; k=random.choice([1,.4,.15]); G.append(tuple(u+random.choice([0,.5,-.5])*(v-u)+random.gauss(0,s*k)*(random.random()<.6) for u,v,s in zip(a,b,S)))
    if A:
        for i in range(0,len(G),2):
            x,y,p,X,Z,Y,b=G[i]; E=eye_at(x); k=1+random.gauss(-.03,.03); G[i]=(x,y,p,E[0]+k*(X-E[0]),E[2]+k*(Z-E[2]),Y,b)
    I=ren([mk(g) for g in G]); A+=[(loss(i),g) for i,g in zip(I,G)]
A.sort(key=lambda a:a[0]); pickle.dump(A,open(f,'wb')); print(len(A),time.time()-t0)
for a in A[:4]: print(round(a[0],4),[round(v,3) for v in a[1]])
I=ren([mk(A[0][1])])[0].crop((265,101,549,313)); o=Image.new('RGB',(1136,424)); o.paste(W.resize((568,H*2)),(0,0)); o.paste(I.resize((568,424)),(568,0)); o.save('/tmp/w/A.png')
