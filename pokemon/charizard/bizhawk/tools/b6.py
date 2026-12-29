from bb import *
e=BB('g'); menu(e); e.load('/srv/bz/w/n7000.st'); e.log=pickle.load(open('/srv/bz/w/f.log','rb'))[:7000]; e.n=7000
while e.n<7640:
    e.step()
    if e.n%20==0:
        S=e.snap(); c=S['p'].get(5); print(e.n,e.w(0x80040CF4),[round(x) for x in S['eye']],round(S['prog'],3),c and ([round(x) for x in c['P']],hex(c['an'])[-4:]),flush=True)
    if e.n in(7200,7300,7360): e.save('/srv/bz/w/n%d.st'%e.n)
pickle.dump(e.log,open('/srv/bz/w/g.log','wb')); e.close()
