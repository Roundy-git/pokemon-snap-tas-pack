from pg import *
e=Biz('fin2',secs=100); e.load('/srv/bz/w/fin.State'); e.c={}; e.log=[]; T='/mnt/project-files/pokemon/diglett/tools/'
for nm in ('A','B0','C'):
    l=pickle.load(open(T+'end%s.p'%nm,'rb')); print(nm,len(l),[ (i,x) for i,x in enumerate(l) if x[0] or x[1] or x[2]][:12])
    for i,b in enumerate(l): e.step(*b)
    e.shot('/srv/bz/w/end_%s.png'%nm)
for i in range(7):
    e.step('A'); e.step('A')
    for k in range(100): e.step('')
    e.shot('/srv/bz/w/end_o%d.png'%i)
for i in range(200): e.step('')
e.shot('/srv/bz/w/end_z.png'); pickle.dump(e.log,open('endlog.p','wb')); e.close()
