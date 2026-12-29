from B import *
from PIL import Image,ImageDraw
def rend(E,yw,pt,mons,W=512,H=384,fov=30):
    E=np.array(E,'f8'); cy,sy,cp,sp=math.cos(yw),math.sin(yw),math.cos(pt),math.sin(pt); F=np.array([[-cy,0,sy],[-sp*sy,cp,-sp*cy],[cp*sy,sp,cp*cy]]); k=H/2/math.tan(math.radians(fov/2))
    im=np.zeros((H,W,3),'u1'); im[:]=(170,190,225); zb=np.full((H,W),1e9)
    c=T.mean(1); near=np.hypot(c[:,0]-E[0],c[:,2]-E[2])<2500; objs=[(T[near].astype('f8'),None)]
    for n,(a,t,x,y,z,yaw) in enumerate(mons):
        t=int(round(t)); t=t&~1 if a==1 else t; m=M[(a,float(t))][0].astype('f8'); C_,s=math.cos(yaw),math.sin(yaw); objs.append((np.stack([m[...,0]*C_+m[...,2]*s+x,m[...,1]+y,-m[...,0]*s+m[...,2]*C_+z],-1),[(225,70,60),(60,90,200),(230,190,60)][n]))
    for tr,col in objs:
        c=(tr-E)@F.T
        for ti,t in enumerate(c):
            if (t[:,2]<12).any(): continue
            s=np.stack([W/2+k*t[:,0]/t[:,2],H/2-k*t[:,1]/t[:,2]],1); x0,y0=np.floor(s.min(0)).astype(int); x1,y1=np.ceil(s.max(0)).astype(int); x0=max(x0,0);y0=max(y0,0);x1=min(x1,W-1);y1=min(y1,H-1)
            if x0>x1 or y0>y1: continue
            d=(s[1,0]-s[0,0])*(s[2,1]-s[0,1])-(s[2,0]-s[0,0])*(s[1,1]-s[0,1])
            if abs(d)<1e-9: continue
            w=tr[ti]; nn=np.cross(w[1]-w[0],w[2]-w[0]); nn=nn/(np.linalg.norm(nn)+1e-9)
            yy,xx=np.mgrid[y0:y1+1,x0:x1+1]; b=((xx-s[0,0])*(s[2,1]-s[0,1])-(s[2,0]-s[0,0])*(yy-s[0,1]))/d; g=((s[1,0]-s[0,0])*(yy-s[0,1])-(xx-s[0,0])*(s[1,1]-s[0,1]))/d
            iz=(1-b-g)/t[0,2]+b/t[1,2]+g/t[2,2]; ok=(b>=0)&(g>=0)&(b+g<=1); zz=np.where(ok,1/np.maximum(iz,1e-9),1e9); mm=zz<zb[y0:y1+1,x0:x1+1]
            l=.55+.45*abs(nn@np.array([.4,.8,.45])); base=col or ((40,120,100) if w[:,1].max()<3 else (90,120,50)); im[y0:y1+1,x0:x1+1][mm]=[int(q*l) for q in base]; zb[y0:y1+1,x0:x1+1][mm]=zz[mm]
    return Image.fromarray(im)
def rv(v,**k):
    x,z=rail(v[0],v[1]); return rend((x,v[2],z),v[3],v[4],[(int(v[8+5*j]),v[9+5*j],v[5+5*j],gnd(v[5+5*j],v[6+5*j])[1],v[6+5*j],v[7+5*j]) for j in range(3)],**k)
def sheet(B,fn,cols=3,W=420):
    H=W*3//4; S=Image.new('RGB',(cols*W,-(-len(B)//cols)*H))
    for i,(s,v) in enumerate(B): S.paste(rv(v,W=W,H=H),(i%cols*W,i//cols*H)); ImageDraw.Draw(S).text((i%cols*W+5,i//cols*H+5),'%d q%.2f'%(s,v[0]),fill=(0,0,0))
    S.save(fn)
if __name__=='__main__':
    B=[]
    for f in sys.argv[2:]: B+=pickle.load(open(f,'rb'))[:5]
    sheet(sorted(B,key=lambda a:-a[0])[:9],sys.argv[1])
