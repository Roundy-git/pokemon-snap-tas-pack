from real import *
import ph; from PIL import Image,ImageDraw
W,H=64,48; N=W*H
def lab(rec):
    M=[m for m in mons_of(rec) if m['id']==121]; eye,at,l,b,_=view_of(rec); 
    s,m=compose(l,b,M,eye); buf=(C.c_uint8*(N*3*25))(); q=shoot(s,eye,at,m,seg=s['seg'],out=buf); a=np.frombuffer(buf,np.uint8)
    z=[np.frombuffer(a[i*3*N:i*3*N+2*N].tobytes(),np.uint16).reshape(H,W) for i in range(25)]
    im=np.zeros((H,W,3),np.uint8); im[:]=(60,75,90); im[z[0]==0xfffc]=(150,195,225)
    col=[(230,170,40),(150,80,200),(220,60,90)]
    for k in range(3):
        o=z[1+k]; im[(o!=0xfffc)&(o==z[0])]=col[k]
    return q.total,im
r=open('ref_photos.bin','rb').read()[3*0x3a0:4*0x3a0]; b=open('best.bin','rb').read()
P=[('Icy 5020',r),('Lucky random ride 5080',b[3*0x3a0:]),('Best found 5180',b[0x3a0:2*0x3a0])]
c=Image.new('RGB',(3*400+20,340),(20,20,20)); d=ImageDraw.Draw(c)
for i,(t,x) in enumerate(P):
    q,im=lab(x); print(t,q); c.paste(Image.fromarray(im).resize((384,288),0),(10+i*400,40)); d.text((12+i*400,14),t,fill=(255,255,255))
c.save('/mnt/project-files/pokemon/starmie/compare.png')
