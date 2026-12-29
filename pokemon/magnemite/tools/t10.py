from ctl import *
e=Biz('t10'); e.load(S+'fwd.State'); c=Ctl(e)
for i in range(4): c.step()
for tgt in((.98,-.1),(1.55,-.13),(1.7,-.4)):
    r=c.aim(*tgt); print(tgt,r,[round(v,3) for v in cross(e)[:2]],'p',round(cross(e)[2]['p'],4),'stick',c.x,c.y,len(c.log))
print(c.log[::6])
e.close()
