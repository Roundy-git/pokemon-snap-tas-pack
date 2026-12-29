from zb import *; from oracle import prun; from PIL import Image; import sys
# render scoring image masks
def draw(q,a,fn):
    o=prun([photo(a,q)],dump=True); r=o[0]; o1,z=(r[0],r[1]) if isinstance(r,tuple) else (r,None); print(o1['score'],o1['clr'][:3]); b=np.frombuffer(z,'>u2')[:3072].reshape(48,64); 
    im=np.zeros((48,64,3),'u1'); im[...,0]=(b>>11&31)*8; im[...,1]=(b>>6&31)*8; im[...,2]=(b>>1&31)*8; Image.fromarray(im).resize((512,384),0).save(fn)
for i,f in enumerate(sys.argv[1:]):
    Q=pickle.load(open(f,'rb')); draw(Q[0][3],Q[0][2],'/tmp/z/v%d.png'%i)
