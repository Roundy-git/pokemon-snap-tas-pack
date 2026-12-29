from lib2 import *
import itertools
e=start('b2','b78'); e.watch=True
# r=16 then C_Up; nudge stick up; C_Up at step k after; look for HL->HR gap 9-10
r=int(sys.argv[1]); lo(e,'b78'); e.go('R',r); e.go('',2); e.go('C_Up',2); 
while e.st()['z']<3301.5-6000-50*4.08: e.go()
e.save('/srv/bz/w/pre.State'); base=list(e.log); print('pre',e.st(),len(base),flush=True)
for amp,n in ((50,20),(50,24),(50,28),(50,32)):
  lo(e,'pre'); e.go('',1); t0=e.st()['T']
  for i in range(n): e.go('',1,0,amp)
  p=ang(cam(e))[1]; e.go('',34-n); e.save('/srv/bz/w/x.State')
  k0=0
  while 'HL' not in e.sp and len(e.log)<80: e.go(); k0+=1
  e.go('C_Up',2); 
  while 'HR' not in e.sp and len(e.log)<120: e.go()
  e.save('/srv/bz/w/hr_%d.State'%n); pickle.dump(base+e.log,open('hr_%d.log'%n,'wb'))
  print(amp,n,'pitch',round(p,3),'k0',k0,e.sp,flush=True)
e.close(); pickle.dump(base,open('pre.log','wb'))
