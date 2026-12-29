from lib2 import *
e=start('p2'+sys.argv[1].replace(',','_'),'b78'); e.watch=True
B0=pickle.load(open('b78.log','rb'))
def t(c,n=14): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
for r in map(int,sys.argv[1].split(',')):
  for n,th in ((30,-2649.8),(30,-2647.4),(29,-2647.4),(31,-2647.4)):
    lo(e,'b78'); KEY.clear(); e.go('R',r); e.go('',2); e.go('C_Up',2)
    while e.st()['z']<3301.5-6000-50*4.08: e.go()
    e.go('',1); e.go('',n,0,50); e.go('',34-n)
    while 'HL' not in e.sp and len(e.log)<600: e.go()
    e.go('C_Up',2)
    while 'HR' not in e.sp and len(e.log)<600: e.go()
    # reload trick not possible: press right after HR shows
    L0=list(e.log); e.save('/srv/bz/w/pp%d.State'%r); sp=dict(e.sp)
    t('L',16); t('L',16)
    while e.st()['z']<th and 'LOW' not in e.sp: e.go()
    t('U')
    while 'LOW' not in e.sp and len(e.log)<700: e.go()
    a=[e.sp.get(k,(0,))[0] for k in('HL','HR','LOW')]; nm='R%d_%d_%d'%(r,n,-th); e.save('/srv/bz/w/%s.State'%nm); pickle.dump(B0+e.log,open(nm+'.log','wb'))
    print(nm,'LOW T',a[2],'g',a[1]-a[0],a[2]-a[1],'z',round(e.st()['z'],1),'at',e.sp['LOW'],flush=True)
e.close()
