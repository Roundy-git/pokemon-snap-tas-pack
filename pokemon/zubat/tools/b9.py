from lib2 import *
tag=sys.argv[1]; W=[int(x) for x in sys.argv[2].split(',')]
e=start('b9'+tag,'pre'); e.watch=True; base=pickle.load(open('pre.log','rb'))
def turn(b,n=16): e.go(b,2); e.go('',n)
for w in W:
    lo(e,'pre'); KEY.clear(); e.go(); e.go('',w); turn('C_Left'); turn('C_Left')
    while e.st()['z']<-2682.5-4*2.45*1.0-12: e.go('',2)
    e.save('/srv/bz/w/q%s.State'%tag); pl=e.log[1:]; sp=dict(e.sp)
    for m in range(0,14,2):
        lo(e,'q'+tag); e.go(); e.sp=dict(sp); e.go('',m); hr0='HR' in e.sp
        for c in ('C_Right','C_Left','C_Right'): turn(c)
        while 'LOW' not in e.sp and len(e.log)<150: e.go()
        a=[e.sp.get(k,(0,))[0] for k in('HL','HR','LOW')]; s=e.st(); n='B%d_%d'%(w,m)
        e.save('/srv/bz/w/%s.State'%n); pickle.dump(base+pl+e.log,open(n+'.log','wb'))
        print(n,'HL %d g1 %d g2 %d'%(a[0],a[1]-a[0],a[2]-a[1]),'pre' if not hr0 else 'post','z',round(s['z'],1),flush=True)
        if hr0: break
e.close()
