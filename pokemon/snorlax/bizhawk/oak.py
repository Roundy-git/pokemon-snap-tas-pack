from tr import *
mk=len(sys.argv)>1 and sys.argv[1]=='make'
def seq(ev,n): 
    v=[('',0,0)]*n
    for f,w,b,x,y in ev:
        for j in range(w): v[f+j]=(b,x,y)
    return v
T={'d':seq([(10,3,'B',0,0),(60,4,'',0,-100),(85,4,'',0,-100),(120,3,'A',0,0)]+[(f,3,'A',0,0) for f in range(200,2300,60)],2300)}
sh={'d':{i:f'/srv/bz/w/ok_{i:04d}.png' for i in range(110,2300,110)}}
os.system('rm -f /srv/bz/w/ok_*'); run('/srv/bz/w/s2207.State',2207,T,'ok',make=2207 if mk else None,shots=sh,movie='/srv/bz/w/new.bk2',t=118)
from PIL import Image; import glob
g=sorted(glob.glob('/srv/bz/w/ok_*.png')); o=Image.new('RGB',(1600,300*((len(g)+3)//4)))
for i,f in enumerate(g): o.paste(Image.open(f).convert('RGB').resize((400,300)),(400*(i%4),300*(i//4)))
o.save('/tmp/w/ok.png'); print(len(g))
