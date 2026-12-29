import pickle,sys,struct,math
from oraclev import *; from ren import ren; from g11 import ok
from PIL import Image
st=pickle.load(open(f'/tmp/w/pool/{sys.argv[1]}.p','rb')); D={e['c']['tag']:e for e in st['pool']}; P=[pickle.load(open('/tmp/w/p5940.p','rb'))]
for t in sys.argv[2:]:
    t,*j=t.split(':'); q=[p for p in pickle.load(open(f'/tmp/w/{t}.ph','rb'))]; P.append(q[int(j[0]) if j else D[t]['j']])
r=prun(P); 
for p,x in zip(P,r):
    E=struct.unpack('>3f',p[8:20]); A=struct.unpack('>3f',p[20:32]); print(x['score'],x['same'],x['clr'][:5],x['tot'][:5],'eye',[round(v) for v in E],'yaw',round(math.degrees(math.atan2(A[0]-E[0],A[2]-E[2]))),'pit',round(math.degrees(math.asin((A[1]-E[1])/20))))
    for i in range(5): 
        w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]
        if w>>19==7: v=getpk(p,i); print('    ',i,'anim bits',hex(w&0x7ffff),'t',round(v[0],1),[round(z) for z in v[1:4]],'yaw',round(math.degrees(v[4])%360))
I=[i.convert('RGB').crop((266,102,547,312)) for i in ren(P)]; o=Image.new('RGB',(281*len(I),210)); [o.paste(i,(281*k,0)) for k,i in enumerate(I)]; o.resize((o.width*3//2,315)).save('/tmp/w/sh/cmp.png')
