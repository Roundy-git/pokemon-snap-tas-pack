from lib2 import *
S=sys.argv[1]; mode=sys.argv[2]; e=start('h1'+mode,S); e.watch=False; e.go()
def t(c,n=16): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
def P(m): 
    s=e.st(); c=cam(e); a=ang(c); print(m,s['T'],s['b'],round(s['z'],1),'yaw %.2f pitch %.3f'%a,flush=True)
if mode=='hold':
    P('start'); t('L')
    for k in range(30): t('LR'[k%2]); P(k) if k%3==0 or k<8 else 0
elif mode=='pitch':
    # pitch rate: during freeze and moving
    t('L'); t('L'); P('back')
    e.go('C_Up',2)
    for k in range(8): e.go('',2,0,80); P('frz')
    for k in range(20): e.go('',2,0,80); P('mov')
elif mode=='zoom':
    t('L'); t('L'); e.go('C_Up',2); 
    for k in range(20): e.go('Z',2,0,80); P('Z')
    for k in range(12): e.go('',2); P('out')
elif mode=='neg':
    t('L'); t('L'); e.go('C_Up',2); e.go('',14)
    for amp in (30,50,80):
        for k in range(6): e.go('',2,0,amp); P(amp)
e.close()
