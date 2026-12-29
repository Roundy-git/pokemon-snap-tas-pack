import struct,numpy as np
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
V=0x80321560-0x709340
def U(v): return struct.unpack('>I',r[v-V:v-V+4])[0]
def F(v,n): return struct.unpack('>%df'%n,r[v-V:v-V+4*n])
P,T=U(0x80321560),U(0x80321564)
print(hex(P),hex(T))
def raw(a,n): return struct.unpack('>%dI'%n,r[a-V:a-V+4*n])
for i in range(6): print(F(T+28*i,3),[hex(x) for x in raw(T+28*i+12,4)])
for i in range(4): print(F(P+20*i,4),hex(U(P+20*i+16)))
N=[]
n=0
# nodes until out
import sys
sys.setrecursionlimit(9999)
def tree(i,xs,zs,idx,ty,h,pid):
    A=F(T+28*i,3); lc,rc,lp,rp=raw(T+28*i+12,4)
    m=A[0]*xs[idx]+A[1]*zs[idx]+A[2]<=0
    for sel,p,c in((m,rp,rc),(~m,lp,lc)):
        j=idx[sel]
        if not len(j): continue
        if p!=0xffffffff:
            a,b,cc,d=F(P+20*p,4); ty[j]=U(P+20*p+16)>>8; pid[j]=p; h[j]=0 if cc==0 else -(a*xs[j]+b*zs[j]+d)/cc
        elif c!=0xffffffff: tree(c,xs,zs,j,ty,h,pid)
        else: ty[j]=0
def raster(x0,x1,z0,z1,st):
    X,Z=np.meshgrid(np.arange(x0,x1,st),np.arange(z0,z1,st)); s=X.shape; X=X.ravel();Z=Z.ravel()
    ty=np.zeros(len(X),int);h=np.zeros(len(X));pid=-np.ones(len(X),int); tree(0,X,Z,np.arange(len(X)),ty,h,pid); return ty.reshape(s),h.reshape(s),pid.reshape(s)
FORB={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
if __name__=='__main__':
    ty,h,pid=raster(-200,200,-200,200,.5); 
    v,c=np.unique(ty,return_counts=True); print([(hex(a),b) for a,b in zip(v,c)])
    from PIL import Image
    im=np.zeros(ty.shape+(3,),np.uint8); im[...,0]=ty>>16; im[...,1]=ty>>8&255; im[...,2]=ty&255
    Image.fromarray(im).save('ty.png')
