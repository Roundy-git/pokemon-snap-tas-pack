import sys,time,pickle; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
import tr,zipfile
L=[l for l in zipfile.ZipFile('/srv/bz/w/bf4940.bk2').read('Input Log.txt').decode().split('\n') if l.startswith('|')]
I=[tr.parse(l) for l in L]; e=Biz('trace',movie='/srv/bz/w/bf4940.bk2',secs=100); R=[]; seen=-1
for n,(b,x,y) in enumerate(I[:2955]):
    e.step(b,x,y)
    if n>1500 and n%6==0:
        bl=e.w(0x80366BAC); bl=e.w(bl) if bl>>24==0x80 else -1
        o=[(hex(q['o'])[-4:],round(q['path'],4),round(q['t'],1),hex(q['an'])[-4:],round(q['p'][1]),[round(v) for v in q['p']]) for q in objs(e) if q['id']==12]
        R.append((n,bl,round(cart(e)[0],3),o))
        if bl!=seen: seen=bl; print('block',bl,'at',n)
pickle.dump(R,open('/srv/bz/bfw/trace.p','wb'))
for r in R:
    if r[1]>=3 and r[0]%48==0 or r[0]>2850: print(r[0],r[1],r[2],[(q[0],q[1],q[3],q[4]) for q in r[3]])
print(cam(e)); e.close()
