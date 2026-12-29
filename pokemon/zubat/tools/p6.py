from lib2 import *
import zb
NS=tuple(map(int,sys.argv[3].split(',')));d=sys.argv[1]; e=start('p5%s%s_%s'%(d,sys.argv[3].replace(',','_'),sys.argv[2].replace(',','_')),'b78d'+d); e.watch=True; tg='%s%s_%s'%(d,sys.argv[3].replace(',','_'),sys.argv[2].replace(',','_'))
def t(c,n=14): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
def ages():
    s=e.st(); o={}
    for k,z in e.zub().items():
        i='HL HR LOW'.split().index(k); p=np.array([z['x'],z['y'],z['z']])-(np.array([1000,0,6000]) if s['b']==3 else 0); D=np.linalg.norm(zb.PA[i][:,:3]-p,axis=1); j=int(D.argmin()); o[k]=(j,round(float(D[j]),1),round(z['at']))
    return s['T'],o
import numpy as np
for r in map(int,sys.argv[2].split(',')):
    lo(e,'b78d'+d); KEY.clear(); e.go('R',r); e.go('',2); e.go('C_Up',2)
    while e.st()['z']<3301.5-6000-50*4.08: e.go()
    e.save('/srv/bz/w/pq%s.State'%tg)
    for n in NS:
        def pre(cut):
            lo(e,'pq'+tg); KEY.clear(); e.go('',1); e.go('',n,0,50); e.go('',34-n)
            while 'HL' not in e.sp: e.go()
            e.go('C_Up',2)
            if cut is None:
                k=0
                while 'HR' not in e.sp: e.go(); k+=1
                return k
            e.go('',cut)
        K=pre(None); pre(K-1); t('L',16); t('L',16); s1=dict(e.sp); e.save('/srv/bz/w/pr%s.State'%tg)
        for m in (4,6,8,10):
            lo(e,'pr'+tg); e.sp=dict(s1); e.go('',m); t('U')
            while 'LOW' not in e.sp and len(e.log)<300: e.go()
            nm='V%s_%d_%d_%d'%(d,r,n,m); e.save('/srv/bz/w/%s.State'%nm); z=e.st()['z']; e.go('',8); T,A=ages(); a=[A[k][0] for k in ('HL','HR','LOW')]
            print(nm,'T0',T-a[2],'g',a[0]-a[1],a[1]-a[2],'z',round(z,1),[(v[1],(v[2]-2*T)%64) for v in A.values()],flush=True)
e.close()
