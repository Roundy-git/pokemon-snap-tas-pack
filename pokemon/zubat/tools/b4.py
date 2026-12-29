from lib2 import *
e=start('b4','hr_28'); e.watch=True
for S in ('hr_28','hr_24'):
  base=pickle.load(open(S+'.log','rb'))
  for w in (6,8,10,12,14):
    lo(e,S); e.go(); e.sp={'HL':0,'HR':0}; e.go('C_Left',2); e.go('',16); e.go('C_Left',2); e.go('',16+w); e.go('C_Right',2); e.go('',15)
    while 'LOW' not in e.sp and len(e.log)<150: e.go()
    s=e.st(); n='%s_w%d'%(S,w); e.save('/srv/bz/w/%s.State'%n); pickle.dump(base+e.log[1:],open(n+'.log','wb'))
    print(n,'LOW',e.sp['LOW'],'end T',s['T'],'z',round(s['z'],1),flush=True)
e.close()
