from land import *
L=Land('o','i'); r=L.go(8329,-381.01+0.01,15); lg=r[5]; e=L.e; pickle.dump(lg,open('/srv/bz/w/final_part.log','wb')); print(r[1:5],len(lg)); t0=time.time()
e.save('/srv/bz/w/end0.st')
while time.time()-t0<70 and e.n<10600:
    n=e.n; b=''
    if n>8700 and n%60<3: b='A'
    e.step(b)
    if e.n%150==0: e.shot('/srv/bz/w/e%d.png'%e.n)
    if e.n%300==0: e.save('/srv/bz/w/e%d.st'%e.n)
print(e.n); pickle.dump(e.log,open('/srv/bz/w/end1.log','wb')); e.close()
