import pickle,numpy as np,math; from pol import *; from PIL import Image,ImageDraw
def draw(s,e,at,W=480,H=360):
    im=Image.new('RGB',(W,H),(150,185,225)); d=ImageDraw.Draw(im); M=np.asarray(s['mats']).reshape(-1,4,4)/65536.; v=s['verts']
    w=np.einsum('ij,ijk->ik',np.c_[v[:,1:4],np.ones(len(v))],M[v[:,0].astype(int)])[:,:3]
    f=np.array(at,float)-e; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); c=(w-e)@np.array([r,u,f]).T; F=H/2/math.tan(math.radians(15))
    T=[]
    for g,a,b in s['seg']:
        for t in s['tris'][a:b,:3]:
            q=c[t]
            if (q[:,2]<8).all(): continue
            o=[]
            for i in range(3):
                A,B=q[i],q[(i+1)%3]
                if A[2]>=8: o.append(A)
                if (A[2]>=8)!=(B[2]>=8): o.append(A+(B-A)*(8-A[2])/(B[2]-A[2]))
            o=np.array(o); n=np.cross(w[t[1]]-w[t[0]],w[t[2]]-w[t[0]]); L=np.linalg.norm(n)
            if L==0: continue
            if g>=0 and n@(w[t[0]]-e)>0: continue
            k=.55+.45*abs(n@np.array([.35,.85,.4]))/L; col=(70,95,60) if g<0 else (150,215,60)
            T.append((-(o[:,2].mean() if g>=0 else o[:,2].max()),[(W/2+p[0]/p[2]*F,H/2-p[1]/p[2]*F) for p in o],tuple(int(x*k) for x in col)))
    for z,p,col in sorted(T,key=lambda t:t[0]): d.polygon([(max(-5000,min(5000,x)),max(-5000,min(5000,y))) for x,y in p],fill=col)
    return im
out=[]
b=open('/srv/work/mv/p4840.bin','rb').read(); e,a,l,bl,lk=view_of(b); s,m=compose(3,3,[q for q in mons_of(b) if q['id']==11],e); out.append(('Current TAS, 4840',draw(s,e,a)))
G=pickle.load(open('/srv/work/GC.p','rb'))[0][3]
C=[]
import glob
for f in glob.glob('/srv/work/Gc_*.p'): C+=pickle.load(open(f,'rb'))
for n,x in (('Simulated 4900, back one jumping',G),('Simulated 4530, looking up at them',max(C,key=lambda c:c[0])[1])):
    e=eye(x['m'],x['cp'],x['y']); s,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,h in x['S']))
    for k,q in enumerate(x['S']): move(s,m,k,(P[k][0],yk(k,q),P[k][1]),P[k][2])
    out.append((n,draw(s,e,at_of(e,x['w'],x['p']))))
W=Image.new('RGB',(480*3+20,390),'white'); d=ImageDraw.Draw(W)
from PIL import ImageFont
for i,(n,im) in enumerate(out): W.paste(im,(i*490,30)); d.text((i*490+6,6),n,fill='black',font=ImageFont.load_default(18))
import os; os.makedirs('/mnt/project-files/pokemon/metapod/sim',exist_ok=True); W.save('/mnt/project-files/pokemon/metapod/Metapod_simulated.png')
