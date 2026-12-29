from c3 import *
src,dst=sys.argv[1:3]; t=time.time(); G={1:(1050,-250,400),2:(880,1330,85)}
c=C3(dst,G); c.load(pickle.load(open(src+'.p','rb'))); p=P3(c); left_pair(c,p)
turn_to(c,p,1.6); print(info(c,p),view(c.e)[1:],c.sn//16%2); print(photo(c,1))
for i in range(4): c.step(raw=True)
print(view(c.e)[1:],c.e.w(0x80382BFC),c.sn//16%2)
c.goals[3]=(-280,2890,110); c.look()
recover(c)
pickle.dump(c.save('ph'),open(dst+'_ph.p','wb'))
print('evolve 1',evolve(c,p,1,1.6,t,95),info(c,p),time.time()-t); pickle.dump(c.save('end'),open(dst+'.p','wb')); 

print('evolve 2',evolve(c,p,2,1.3,t,105),info(c,p),time.time()-t); pickle.dump(c.save('end2'),open(dst+'b.p','wb')); c.e.close()
