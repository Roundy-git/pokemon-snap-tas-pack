import re,sys
src=open('/mnt/project-files/pokemon/ditto/tools/pic.py').read().split('\n'); a=[i for i,l in enumerate(src) if l.startswith('def draw')][0]; b=[i for i,l in enumerate(src) if l.startswith('P=[]')][0]
from ver2 import *
from PIL import Image,ImageDraw,ImageFont
W,H=480,360; exec('\n'.join(src[a:b]).replace("'cave',1","'volcano',5").replace('(240,150,195),(225,130,205),(250,170,175)','(245,150,50),(225,125,45),(250,185,90)').replace('[18,22,40]','[150,85,50]'))
import glob,matplotlib
ft=ImageFont.truetype(matplotlib.get_data_path()+'/fonts/ttf/DejaVuSans.ttf',17)
d2=pickle.load(open('dyn2.p','rb')); con=pickle.load(open('con1.p','rb')); c=[v for k,v in con.items() if k[0]=='C'][0][0][1]; fr=pickle.load(open('ann_6.p','rb'))[0][1]
A=[r for r in d2 if r[0]=='A']; print('A in list',[round(r[1]) for r in A])
def cam(S): return tuple(map(float,S['eye'])),tuple(map(float,at_of(S['eye'],S['yaw'],S['pitch'])))
def item(S,m,t): e,a=cam(S); M=[G(q[0],q[1],(q[2],q[3],q[4]),q[5]) for q in m]; return record(2,5,e,a,M),e,a,M,t
L=[item(*d2[0][2],'Best full sequence, ball throw checked: %d'),item(c,c['m'],'Rules kept, walking not checked: %d'),item(fr,fr['m'],'Placed by hand, not reachable: %d')]
P=prun([l[0] for l in L]); print([p['score'] for p in P])
S_=Image.new('RGB',(1490,400),(20,20,20)); dr=ImageDraw.Draw(S_)
for i,(l,p) in enumerate(zip(L,P)): S_.paste(draw(l[1],l[2],l[3]),(5+i*495,35)); dr.text((8+i*495,8),l[4]%p['score'],fill=(255,255,255),font=ft)
S_.save('growlithe_simulated.png'); pickle.dump([l[0] for l in L],open('final_records.p','wb'))
