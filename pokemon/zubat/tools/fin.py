import r1; from w2 import *
from j0sig import sig
def t(e,c,n=14): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
def ride(e,r=5,n=28,K=None):
    """from b78d6 to low Zubat spawn. no loads. returns after V state"""
    e.watch=True; e.sp={}; KEY.clear(); e.go('R',r); e.go('',2); e.go('C_Up',2)
    while e.st()['z']<3301.5-6000-50*4.08: e.go()
    print('pq',sig(e)); KEY.clear(); e.sp={}; e.go('',1); e.go('',n,0,50); e.go('',34-n)
    while 'HL' not in e.sp: e.go()
    e.go('C_Up',2)
    if K is None:
        k=0
        while 'HR' not in e.sp: e.go(); k+=1
        return k
    e.go('',K-1); t(e,'L',16); t(e,'L',16); e.go('',6); t(e,'U')
    while 'LOW' not in e.sp: e.go()
    print('V',sig(e),flush=True); e.watch=False
if __name__=='__main__':
    e=start('fin','b78d6'); K=ride(e); print('K',K); lo(e,'b78d6'); ride(e,K=K); print(len(e.log)); e.close()
