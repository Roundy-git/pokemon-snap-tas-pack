from lib2 import *
e=start('b7','pre'); e.watch=True
base=pickle.load(open('pre.log','rb'))
def turn(b,n=16): e.go(b,2); e.go('',n)
for w in range(0,8,2):
  for pat in ('LLL','LLR'):
    lo(e,'pre'); KEY.clear(); e.go(); e.go('',w); 
    turn('C_Left'); turn('C_Left')
    while 'HR' not in e.sp and len(e.log)<200: e.go()
    # align to even T
    s=e.st(); 
    z0=s['z']
    for j,c in enumerate(pat): turn('C_Left' if c=='L' else 'C_Right',16)
    while 'LOW' not in e.sp and len(e.log)<260: e.go()
    S=e.st(); n='bk_%s%d'%(pat,w); e.save('/srv/bz/w/%s.State'%n); pickle.dump(base+e.log[1:],open(n+'.log','wb'))
    a=[e.sp[k][0] for k in('HL','HR','LOW')]; print(n,a,'g1',a[1]-a[0],'g2',a[2]-a[1],'z after HR',round(z0,1),'end',S['T'],round(S['z'],1),flush=True)
e.close()
