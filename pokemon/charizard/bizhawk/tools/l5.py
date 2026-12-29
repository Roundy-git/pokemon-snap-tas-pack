from bb import *
e=BB('p'); menu(e); e.load('/srv/bz/w/e9300.st'); e.log=pickle.load(open('/srv/bz/w/end1.log','rb'))[:9300]; e.n=9300; t0=time.time()
def w(k):
    for _ in range(k): e.step()
def pr(b,x=0,y=0,k=3):
    for _ in range(k): e.step(b,x,y)
w(20); pr('B'); w(60); pr('',0,-80); w(20); pr('',0,-80); w(25); e.shot('/srv/bz/w/q0.png'); pr('A'); i=1
while time.time()-t0<72 and e.n<11500:
    w(67); pr('A') 
    if i%3==0: e.shot('/srv/bz/w/q%d.png'%(i//3))
    i+=1
print(e.n,i); pickle.dump(e.log,open('/srv/bz/w/end2.log','wb')); e.close()
