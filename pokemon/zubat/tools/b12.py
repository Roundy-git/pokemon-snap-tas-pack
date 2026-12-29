from lib2 import *
S,X=sys.argv[1:3]; e=start('b12'+S+X,'pre'); e.watch=True; B=pickle.load(open('pre.log','rb')); LG=pickle.load(open(S+'.log','rb'))[len(B):]
def rep(l): 
    for r in l: e.go(r[0],1,r[1],r[2])
def t(c,n=14): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
rep(LG[:-1]); t('L',16); t('L',16); l0=list(e.log); s0=dict(e.sp); e.save('/srv/bz/w/d%s%s.State'%(S,X))
for m in (4,6,8,10):
    lo(e,'d'+S+X); e.go(); e.sp=dict(s0); e.go('',m-1 if m else 0); z=e.st()['z']
    if 'LOW' in e.sp: print('late',m); break
    t(X)
    while 'LOW' not in e.sp and len(e.log)<300: e.go()
    a=[e.sp.get(k,(0,))[0] for k in('HL','HR','LOW')]; n='F_%s%s%d'%(S,X,m)
    e.save('/srv/bz/w/%s.State'%n); pickle.dump(B+l0+e.log[1:],open(n+'.log','wb'))
    print(n,'g',a[0],a[1]-a[0],a[2]-a[1],'z',round(z,1),round(e.st()['z'],1),flush=True)
e.close()
