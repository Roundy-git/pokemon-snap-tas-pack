import sys; sys.argv=['x']; sys.path[:0]=['/srv/sim','/srv/bz/score']
from ver import *; from PIL import Image,ImageDraw,ImageFont
from score import prun
W,H=480,360
def draw(eye,at,M):
    s,m=compose('cave',1,M,eye); m4=s['mats'].reshape(-1,4,4)/65536.; v=s['verts'].astype(np.int64); X=np.einsum('ni,nij->nj',np.c_[v[:,1:4].astype(float),np.ones(len(v))],m4[v[:,0]])[:,:3]
    e=np.array(eye,float); f=np.array(at,float)-e; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); q=X-e; z=q@f; k=(H/2)/np.tan(np.radians(15)); zz=np.maximum(z,1e-3); px=W/2+q@r*k/zz; py=H/2-q@u*k/zz
    Z=np.full((H,W),1e9); I=np.zeros((H,W,3))+[18,22,40]; col=[(240,150,195),(225,130,205),(250,170,175)]
    for g,a,b in s['seg']:
        for t in s['tris'][a:b]:
            i=t[:3].astype(int)
            if (z[i]<15).any(): continue
            x,y=px[i],py[i]; x0,x1=int(max(0,x.min())),int(min(W-1,x.max()+1)); y0,y1=int(max(0,y.min())),int(min(H-1,y.max()+1))
            if x0>x1 or y0>y1: continue
            d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-6: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); w1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/d; w2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/d; w0=1-w1-w2
            iz=w0/z[i[0]]+w1/z[i[1]]+w2/z[i[2]]; zt=1/np.maximum(iz,1e-9); n=np.cross(X[i[1]]-X[i[0]],X[i[2]]-X[i[0]]); n=n/(np.linalg.norm(n)+1e-9); sh=.45+.55*abs(n@np.array([.35,.8,-.48])); c=np.array(col[g] if g>=0 else (52,72,58))*sh
            k_=(w0>=0)&(w1>=0)&(w2>=0)&(zt<Z[y0:y1+1,x0:x1+1]); Z[y0:y1+1,x0:x1+1][k_]=zt[k_]; I[y0:y1+1,x0:x1+1][k_]=c
    return Image.fromarray(I.clip(0,255).astype(np.uint8))
P=[]
b=open('/mnt/project-files/snap-tools/roundy_save.fla','rb').read()[0xc1a0:0xc1a0+0x3a0]
def rec(r,t): e,a,_,_,_=view_of(r); P.append((draw(tuple(map(float,e)),tuple(map(float,a)),mons_of(r)),t))
rec(b,'Your WR, rebuilt: 5910')
T=pickle.load(open('final_routes.p','rb')); R=pickle.load(open('verR.p','rb')); S=prun([T[0]['rec'],T[2]['rec'],R[1]]); print([s['score'] for s in S])
rec(T[0]['rec'],'Best route with 3 apples: %d'%S[0]['score']); rec(T[2]['rec'],'Second best route: %d'%S[1]['score']); rec(R[1],'Placed by hand, not a route: %d'%S[2]['score'])
S_=Image.new('RGB',(1000,800),(20,20,20)); d=ImageDraw.Draw(S_); import glob; ft=ImageFont.truetype((glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True)+glob.glob('/usr/**/DejaVuSans.ttf',recursive=True)+glob.glob('/home/**/DejaVuSans.ttf',recursive=True))[0],20)
for i,(im,t) in enumerate(P): x,y=10+(i%2)*500,30+(i//2)*395; S_.paste(im,(x,y)); d.text((x,y-26),t,fill=(255,255,255),font=ft)
S_.save('/mnt/project-files/pokemon/ditto/ditto_simulated.png')
