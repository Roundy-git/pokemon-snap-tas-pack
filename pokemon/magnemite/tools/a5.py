from sg import *
e=Biz('a5b'); e.load(S+'n_5_02.State'); O=[]; CC=[0,.1,.25,.4,.5,.6,.75,.9,1.]
t0=time.time(); i=0
while time.time()-t0<80:
    cc=CC[i%9]; i+=1; wf(e,M+4,cc); e.step('R'); s=st(e)
    if s['k']!=5 or s['p']>.3: break
    O.append((s['p'],s['c'],s['eye'],s['yaw'],e.rf(M+0x18),e.rf(M+0x1c),e.rf(M+0x20)))
pickle.dump(O,open('a5b.p','wb')); print(len(O)); print(O[:9]); print(O[-3:])
e.close()
