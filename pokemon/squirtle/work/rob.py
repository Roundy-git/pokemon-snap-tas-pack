import glob; from base import *; from score import prun; from PIL import Image,ImageDraw,ImageFont; from ph import shoot; from concurrent.futures import ThreadPoolExecutor
Q=[]
for f in glob.glob('c_*4_*.p'): Q+=[(q[0],q[1],q[2],f) for q in pickle.load(open(f,'rb')) if len(q[2]['p'])==4]
Q.sort(key=lambda q:-q[0]); PK=[]
one=lambda q:all(a[0]==9 for a in q[2]['a']); reg=lambda q,x0,x1:x0<q[2]['eye'][0]<x1
PK=[('any poses, your area',next(q for q in Q if not one(q) and reg(q,-1100,-900))),('one apple, your area',next(q for q in Q if 'a4' in q[3] and reg(q,-950,-840))),('one apple, farther on',next(q for q in Q if 'a4' in q[3] and reg(q,-700,-500)))]
mk=lambda c,p=None:[dict(id=7,anim=c['a'][i][0],time=c['a'][i][1],pos=(x[0],gh(*x),x[1]),yaw=c['y'][i],pose=80 if c['a'][i][0]==9 else 0) for i,x in enumerate(p or c['p'])]
R=prun([record(5,1,c['eye'],at_of(c['eye'],*c['v']),mk(c)) for _,(a,b,c,d) in PK])
E=np.load('road1.npy'); rg=np.random.default_rng(1); eyes=[]
wm=mons_of(WR); we=view_of(WR)[0]; sq=[q for q in wm if q['id']==7]
BASE=[('your 5930 layout',dict(eye=tuple(map(float,we)),p=[(q['pos'][0],q['pos'][2]) for q in sq],y=[q['yaw'] for q in sq],a=[(q['anim'],q['time']) for q in sq],v=angles(we,view_of(WR)[1])))]
BASE+=[(n,q[2]) for n,q in PK]
for (n,c),g in zip(BASE,[5930]+[r['score'] for r in R]):
    out=[]; terrain('valley',1,c['eye'])
    for sg in (8,16,30):
        def one_(k):
            r=np.random.default_rng(k); p=[(x+r.normal(0,sg),z+r.normal(0,sg)) for x,z in c['p']]; s,m=compose('valley',1,mk(c,p),c['eye']); prep(s); b=best_aim(s,m,c['eye'],top=2)[0]
            return b
        with ThreadPoolExecutor(4) as ex: v=sorted(ex.map(one_,range(32)))
        out.append('off by ~%d: median %d best %d, >5930 %d%%'%(sg,v[16],v[-1],100*sum(x>5930 for x in v)/32))
    print(n,g,'|',' | '.join(out),flush=True)
pickle.dump((BASE,[5930]+[r['score'] for r in R]),open('show.p','wb'))
class ZB_(C.Structure): _fields_=[('z',C.c_uint16*3072),('hz',C.c_uint8*3072)]
col=[(255,120,90),(90,200,120),(90,130,255),(240,210,80)]; S=Image.new('RGB',(1000,800),(20,20,20)); d=ImageDraw.Draw(S); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,((n,c),g) in enumerate(zip(BASE,[5930]+[r['score'] for r in R])):
    s,m=compose('valley',1,mk(c),c['eye']); O=(ZB_*25)(); shoot(s,c['eye'],at_of(c['eye'],*c['v']),m,seg=s['seg'],out=C.byref(O)); Z=np.frombuffer(O[0].z,np.uint16); a=np.zeros((3072,3),np.uint8)+45
    for k in range(4): A=np.frombuffer(O[1+k].z,np.uint16); B=np.frombuffer(O[13+k].z,np.uint16); a[(A!=0xfffc)&(A==Z)&(B!=Z)]=col[k]
    x,y=10+(i%2)*500,30+(i//2)*395; S.paste(Image.fromarray(a.reshape(48,64,3)).resize((480,360),0),(x,y)); d.text((x,y-26),'%s: %d%s'%(n,g,'' if i==0 else ' (not a ride)'),fill=(255,255,255),font=ft)
os.makedirs('/mnt/project-files/pokemon/squirtle/work',exist_ok=True); S.save('/mnt/project-files/pokemon/squirtle/setups.png')
