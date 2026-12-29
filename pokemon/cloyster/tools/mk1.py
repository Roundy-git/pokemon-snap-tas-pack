from B import *
I,_=pickle.load(open('/tmp/cl/gL.p','rb')); g=G('m1',300)
# the Biz log starts with the menu inputs
e=g.e; e.close(); e=Biz('m1b',secs=300); n=0
for b,x,y in I:
    e.step(b,x,y); n+=1
    if n==2100: e.save('/srv/st/A0.State'); pickle.dump(I[:n],open('/tmp/cl/st/A0.root','wb'))
    if n==2640: 
        e.save('/srv/st/A1.State'); pickle.dump(I[:n],open('/tmp/cl/st/A1.root','wb')); c=cart(e); print(c); break
e.close()
