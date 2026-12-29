# screenshots for cues: C-left press, pester aim at grass, pose start, ball throw
import sys; sys.argv=['x','q','65','[]']
from look import *; import pickle,time
lg=pickle.load(open('/srv/bz/w/Fd.log','rb')); e=Biz('hs',secs=58); e.step(); e.load('/srv/bz/w/Gn.State')
for i,(b,x,y) in enumerate(lg):
    if i in (0,20,38,55,100,122): e.shot('/srv/bz/w/hs_%03d.png'%i)
    e.step(b,x,y)
e.close()
