from lib import *
from PIL import Image
e=Biz('end2',secs=200); e.step(); e.load('/srv/bz/w/en_last.State'); n0=e.n; sh=[]; k=[0]
def hold(b,x,y,n):
    for i in range(n):
        if k[0]%60==30: f='/srv/bz/w/eo_%04d.png'%k[0]; e.shot(f); sh.append((k[0],f))
        e.step(b,x,y); k[0]+=1
for _ in range(14): hold('A',0,0,4); hold('',0,0,70)
pickle.dump(e.log[n0:],open('end_log2.p','wb')); e.close()
im=[Image.open(f).convert('RGB').resize((280,210)) for _,f in sh]; W=6; S=Image.new('RGB',(280*W,210*((len(im)+W-1)//W)))
for i,a in enumerate(im): S.paste(a,(280*(i%W),210*(i//W)))
S.save('end2.png'); print([x[0] for x in sh])
