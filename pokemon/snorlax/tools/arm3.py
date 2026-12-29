from arm2 import *
from PIL import Image
def dec(v):
    v=int(v)>>2; e=v>>11; m=v&0x7ff
    return ((m<<[6,5,4,3,2,1,0,0][e])+[0,0x20000,0x30000,0x38000,0x3c000,0x3e000,0x3f000,0x3f800][e])/8
sh=Image.open('/mnt/project-files/pokemon/snorlax/snorlax-4080-shot.png').convert('RGB')
for i,k in((0,3),(11,2)):
    a,z=r[i]; h,c,im,cur,p=masks(a,z,k); Z=np.frombuffer(z,'>u2').reshape(26,48,64); b=Z[14+k]
    ys,xs=np.nonzero(c); beh=[(x,y,round(dec(b[y,x])),round(dec(p[y,x]))) for y,x in zip(ys,xs) if b[y,x]!=0xfffc and dec(b[y,x])<dec(p[y,x])]
    print('photo',i,'clear',c.sum(),'clear though ground is nearer:',len(beh)); print(beh[:60])
    ys,xs=np.nonzero(h&~c); print('hidden: before nearer',sum(dec(b[y,x])<dec(p[y,x]) for y,x in zip(ys,xs)),'of',len(ys),'cur==p',sum(cur[y,x]==p[y,x] for y,x in zip(ys,xs)),'cur==b',sum(cur[y,x]==b[y,x] for y,x in zip(ys,xs)))
    if i==0:
        S=400/48; ov=sh.copy(); px=ov.load()
        nb=np.zeros((48,64),bool)
        for x,y,_,_ in beh: nb[y,x]=1
        for X in range(60,580):
            for Y in range(43,443):
                cx=int((X-320)/S+32); cy=int((Y-43)/S)
                if 0<=cx<64 and 0<=cy<48 and h[cy,cx]:
                    col=(255,0,255) if nb[cy,cx] else (0,255,0) if c[cy,cx] else (255,0,0)
                    q=px[X,Y]; px[X,Y]=tuple((q[j]+col[j])//2 for j in range(3))
        ov.crop((280,40,600,400)).resize((960,1080)).save('/tmp/w/ov.png')
        np.save('/tmp/w/nb.npy',nb)
