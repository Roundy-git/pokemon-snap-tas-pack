from thr import *
import numpy as np
t0=time.time(); r=Thr('l0',112); src='/srv/bz/w/R43D_5_0.State'; r.load(src); s0=r.steps()
def show(tag):
    a=r.abc(); y,p,E=r.view(); print(tag,'step',r.steps()-s0,'prog %.3f'%cart(r.e)[0],'yaw %.2f pit %.2f'%(y,p),{k:(round(v['q'],3),'H' if v['hov'] else 'f',round(v['y']),'az %.2f el %.2f d %d'%(math.atan2(v['p'][0]-E[0],v['p'][2]-E[2]),math.asin((v['p'][1]-E[1])/np.linalg.norm(np.array(v['p'])-E)),np.linalg.norm(np.array(v['p'])-E))) for k,v in a.items()},flush=True)
show('start'); r.step('C_Right')
for i in range(420):
    r.step()
    if i%30==29: show('i%d'%i)
r.e.close()
