from lib import *
nm=sys.argv[1]; e=open_('cy'); t0=time.time()
for n in range(0,17):
    e.load(W+nm+'.State')
    while T(e)<1421: e.step('R' if T(e)<1401+n else '')
    m=mons(e); print(n,'C yaw %.2f'%m[6]['yaw'],'B %.2f'%m[5]['yaw'],round(m[6]['at'],1),end=' | ',flush=True)
e.close()
