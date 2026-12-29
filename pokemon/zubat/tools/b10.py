from lib2 import *
S=sys.argv[1]; e=start('b10'+S,S); e.watch=True; base=pickle.load(open(S+'.log','rb'))
def turn(b,n=16): e.go(b,2); e.go('',n)
for seq in ('LLR','LRL'):
  for k in (0,2,4,6,8):
    lo(e,S); e.go(); e.sp={'HL':0,'HR':0}; z0=e.st()['z']
    if k: e.go('',k,0,-80)
    pt=cam(e)[3:]
    for c in seq: turn('C_Left' if c=='L' else 'C_Right')
    while 'LOW' not in e.sp and len(e.log)<300: e.go()
    s0=e.st(); Z=e.zub(); n='Q_%s_%s%d'%(S,seq,k); e.save('/srv/bz/w/%s.State'%n); pickle.dump(base+e.log[1:],open(n+'.log','wb'))
    print(n,'steps',len(e.log)-1,'T',e.sp['LOW'],'z0',round(z0,1),'cam',[round(float(v),2) for v in pt],flush=True)
e.close()
