from lib2 import *
S='S11_31_1_8'; mode=sys.argv[1]; e=start('h2'+mode,S); e.watch=False; e.go()
def t(c,n=16): e.go({'L':'C_Left','R':'C_Right','U':'C_Up'}[c],2); e.go('',n)
o=[]
def P(m): 
    s=e.st(); a=ang(cam(e)); o.append('%s %d z%.1f p%.3f y%.2f'%(m,s['T'],s['z'],a[1],a[0]))
t('L'); t('L'); e.go('C_Up',2); 
if mode=='nostick':
    e.go('',12); 
    for k in range(24): e.go('Z'); P('Z')
    for k in range(10): e.go(''); P('o')
elif mode=='tap':
    e.go('',12)
    for k in range(4):
        for j in range(12): e.go('Z',1,0,80); P('Z')
        for j in range(6): e.go('',1,0,80); P('o')
elif mode=='stick':
    e.go('',12)
    for j in range(30): e.go('Z',1,0,80); P('Z')
print(mode); print('\n'.join(o),flush=True); e.close()
