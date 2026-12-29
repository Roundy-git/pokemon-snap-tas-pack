from lib2 import *
r=int(sys.argv[1]); e=start('p3%d'%r,'b78'); e.watch=True; B0=pickle.load(open('b78.log','rb'))
def t(c,n=14): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
for n in ((31,32) if r>12 else (32,31)):
    lo(e,'b78'); KEY.clear(); e.go('R',r); e.go('',2); e.go('C_Up',2)
    while e.st()['z']<3301.5-6000-50*4.08: e.go()
    e.save('/srv/bz/w/pq%d.State'%r); B1=list(e.log)
    def pre(cut):
        lo(e,'pq%d'%r); KEY.clear(); e.go('',1); e.go('',n,0,50); e.go('',34-n)
        while 'HL' not in e.sp: e.go()
        e.go('C_Up',2)
        if cut is None:
            k=0
            while 'HR' not in e.sp: e.go(); k+=1
            return k
        e.go('',cut)
    K=pre(None)
    for c in (1,2):
        pre(K-c); t('L',16); t('L',16); l1=list(e.log); s1=dict(e.sp); e.save('/srv/bz/w/pr%d.State'%r)
        for m in (4,6,8):
            lo(e,'pr%d'%r); e.sp=dict(s1); e.go('',m)
            t('U')
            while 'LOW' not in e.sp and len(e.log)<300: e.go()
            a=[e.sp.get(k,(0,))[0] for k in('HL','HR','LOW')]; nm='S%d_%d_%d_%d'%(r,n,c,m); e.save('/srv/bz/w/%s.State'%nm); pickle.dump(B0+B1+l1+e.log,open(nm+'.log','wb'))
            print(nm,'LOW T',a[2],'g',a[1]-a[0],a[2]-a[1],'z',round(e.st()['z'],1),flush=True)
e.close()
