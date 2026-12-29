from lib import *
PH=0x800B0598; L=pickle.load(open('jj5.log','rb')); print(len(L),flush=True)
ref=pickle.load(open('phg.p','rb'))[4236]
e=Biz('fin',secs=400)
for b in L: e.step(*b)
for i in range(30): e.step('Z')
ph=e.rd(PH,0x3a0); print('replay identical:',ph==ref,flush=True)
for i in range(60): e.step('')
e.shot('/srv/bz/w/fin0.png'); e.save('/srv/bz/w/fin.State'); pickle.dump((list(e.log),ph),open('fin.p','wb')); print(len(e.log))
T='/mnt/project-files/pokemon/diglett/tools/'; e.log=[]
for nm in ('A','B0','C'):
    l=pickle.load(open(T+'end%s.p'%nm,'rb'))
    for b in l: e.step(*b)
    e.shot('/srv/bz/w/end_%s.png'%nm)
for i in range(9):
    e.step('A'); e.step('A')
    for k in range(100): e.step('')
    e.shot('/srv/bz/w/end_o%d.png'%i)
for i in range(200): e.step('')
e.shot('/srv/bz/w/end_z.png'); pickle.dump(e.log,open('endlog.p','wb')); print('end',len(e.log)); e.close()
