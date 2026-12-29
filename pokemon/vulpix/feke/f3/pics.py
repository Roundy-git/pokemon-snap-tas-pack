import sys; sys.argv=['x','1','1','L','1']; exec(open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]); from PIL import ImageFont; import cart
R=pickle.load(open('rank.p','rb')); F=[]
for f in range(1,5): F+=pickle.load(open(f'wrfit2_{f}.p','rb'))
F.sort(key=lambda q:-q[0]); col=[(255,120,90),(90,200,120),(90,130,255)]
def G(x,z): g=Gr(); cart.L.ground(co.c,3,C.c_float(x),C.c_float(z),C.byref(g)); return hex(g.t&0xffffffff)
for t,v,c,f in R: print(t,[G(*p) for p in c['p']])
def pic(c,o=None):
    if c: s,m=build(c); o,r=masks(c,s,m)
    a=np.zeros((48,64,3),np.uint8)+45
    for k in range(3): a[o[k]]=col[k]
    return Image.fromarray(a).resize((480,360),0)
S=Image.new('RGB',(1000,800),(20,20,20)); d=ImageDraw.Draw(S); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
w=Image.open('/tmp/wr.png').resize((480,360))
for i,(im,tx) in enumerate([(w,"Feke's photo: 5700"),(pic(F[0][1]),'My rebuild of it: 5650'),(pic(R[1][2]),'Same poses, better spots: 5860 (not a ride)'),(pic(R[0][2]),'One of them hit instead: 5900 (not a ride)')]):
    x,y=10+(i%2)*500,30+(i//2)*395; S.paste(im,(x,y)); d.text((x,y-26),tx,fill=(255,255,255),font=ft)
S.save('/tmp/layouts.png')
