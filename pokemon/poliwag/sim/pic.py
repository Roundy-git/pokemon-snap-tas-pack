from S import *
from PIL import Image,ImageDraw
def render(v,W=512,H=384,fov=30,anim=2):
    X=[np.interp(v[0],q,c) for c in (r0[0],r0[1],r1[0],r1[1])]; E=np.array([X[0]+(X[2]-X[0])*v[1],v[2],X[1]+(X[3]-X[1])*v[1]])
    cy,sy,cp,sp=math.cos(v[3]),math.sin(v[3]),math.cos(v[4]),math.sin(v[4]); F=np.array([[-cy,0,sy],[-sp*sy,cp,-sp*cy],[cp*sy,sp,cp*cy]]); k=H/2/math.tan(math.radians(fov/2))
    im=np.zeros((H,W,3),'u1'); im[:]=(170,190,225); zb=np.full((H,W),1e9)
    full=terr[0]+O
    objs=[(full,None)]
    mons=[(anim,v[8],v[6],12,v[7],v[9])]+[(0,v[11+3*j],PTS[j][int(v[10+3*j])][0],0,PTS[j][int(v[10+3*j])][1],v[12+3*j]) for j in range(3)]
    for n,(a,t,x,y,z,yw) in enumerate(mons):
        m=M[(a,round(t*2)/2)][0].astype('f8'); c,s=math.cos(yw),math.sin(yw); objs.append((np.stack([m[...,0]*c+m[...,2]*s+x,m[...,1]+y,-m[...,0]*s+m[...,2]*c+z],-1),[(225,70,60),(60,90,200),(70,150,220),(110,80,200)][n]))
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
            l=.55+.45*abs(nn@np.array([.4,.8,.45])); base=col or ((40,120,100) if tr[ti][:,1].max()<3 else (90,120,50)); im[y0:y1+1,x0:x1+1][mm]=[int(q*l) for q in base]; zb[y0:y1+1,x0:x1+1][mm]=zz[mm]
    return Image.fromarray(im)
if __name__=='__main__':
    B=pickle.load(open('best.p','rb'))[:6]; S=Image.new('RGB',(3*512,2*384))
    for i,(s,v) in enumerate(B): S.paste(render(v),(i%3*512,i//3*384)); ImageDraw.Draw(S).text((i%3*512+5,i//3*384+5),'%d'%s,fill=(0,0,0))
    S.save('sheet.png')
