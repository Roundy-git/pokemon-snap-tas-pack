import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
import re
rom=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
o=lambda a: a-0x8009A8C0+0x46270
w=lambda a: struct.unpack('>I',rom[o(a):o(a)+4])[0]
f=lambda a: struct.unpack('>f',rom[o(a):o(a)+4])[0]
src=open('/tmp/w/dec/pokemonsnap/src/app_render/score.c').read(); PB=[int(x) for x in re.search(r'score_PoseBonuses\[\] = \{(.*?)\}',src,re.S).group(1).split(',') if x.strip()]
if __name__=='__main__':
    for i in range(67):
        a=0x800AD4B8+12*i
        if w(a)==137:
            for j in range(w(a+8)): b=w(a+4)+12*j; p=int(f(b)); print(j,p,PB[p] if 0<p<164 else '',hex(w(b+4)),hex(w(b+8)))
    S=[]
    for a in (0xc8e0,0x1d798,0x1e700,0x1e9d4):
        p=sv[a:a+0x3a0]; S.append(p); print(hex(a),p[0]>>1,struct.unpack('>6f',p[8:0x20]))
        for k in range(12):
            h=struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]
            if h>>19==8191: break
            print('  ',h>>19,'unk',(h>>13)&63,'sp',(h>>8)&31,'pose',h&255,[round(x,2) for x in getpk(p,k)])
    for r in prun(S[:1]): print(r)
