from S2 import *
import oracle
from PIL import Image
R=pickle.load(open('s/S2_0.p','rb')); R.sort(key=lambda a:-a[1][0]); C.setsl(200); C.setsm(200)
Q=[r[1][1] for r in R[:6]]
for v,g in zip(Q,oracle.prun([photo(v) for v in Q])): print(round(sc(v)[0]),g['score'],{k:g[k][:3] for k in('wide','px','clr','ctr','tot','pic')}); print(sc(v)[1][:3].tolist())
def pic(v,W=64,H=48,S=8):
    m=mons(v); n=3; D=np.array([a[1:5] for a in m],'f8'); s=(ct.c_int*n)(*[round(a[0]*2) for a in m]); o=(ct.c_int*(5*n))(); d=(ct.c_ubyte*(W*H))(); C.eval2(P(eye(v).astype('f8')),v[3],v[4],n,s,P(D),o,d)
    a=np.array(d).reshape(H,W)&15; pal=np.array([[200,220,240],[230,80,80],[80,160,80],[80,80,230],[240,200,60]],'u1'); im=pal[a]; im[23:25,31:33]//=2
    return Image.fromarray(im.repeat(S,0).repeat(S,1))
if __name__=='__main__':
    im=Image.new('RGB',(512*3,384*2))
    for i,v in enumerate(Q): im.paste(pic(v),(i%3*512,i//3*384))
    im.save('/tmp/cl/dbg.png')
