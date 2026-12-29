from lib import *
from PIL import Image
e=Biz('end',secs=200); e.step(); e.load('/srv/bz/w/full_end.State'); n0=e.n; sh=[]; t0=time.time(); k=[0]
def hold(b,x,y,n,every=30):
    for i in range(n):
        if k[0]%every==0: f='/srv/bz/w/en_%04d.png'%k[0]; e.shot(f); sh.append((k[0],f))
        e.step(b,x,y); k[0]+=1
def tap(b,x=0,y=0,wait=60): hold(b,x,y,4); hold('',0,0,wait)
hold('',0,0,20); tap('Start'); tap('',0,-80,20); tap('A',wait=170)
for _ in range(7): tap('A',wait=60)
tap('B'); tap('',0,-80,16); tap('',0,-80,16); tap('A')
for _ in range(16): tap('A',wait=70)
pickle.dump(e.log[n0:],open('end_log.p','wb')); e.save('/srv/bz/w/en_last.State'); e.close(); print(k[0],time.time()-t0)
im=[Image.open(f).convert('RGB').resize((200,150)) for _,f in sh]; W=9; S=Image.new('RGB',(200*W,150*((len(im)+W-1)//W)))
for i,a in enumerate(im): S.paste(a,(200*(i%W),150*(i//W)))
S.save('end.png'); print([x[0] for x in sh][::9])
