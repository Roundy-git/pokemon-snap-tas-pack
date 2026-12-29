from sg2 import *
b='j23_1.57_98_113'; c=Run('mk',b); n=113
while n<128: c.trk(2.01,.11,mx=60,dead=.012); n+=1
c.keep('j23x_128'); print(cross(c.e)[:2]); c.e.close()
