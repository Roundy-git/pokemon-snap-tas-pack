from ph import *
c=Ctl('w0','/srv/bz/w/n200.State',{}); c.load(pickle.load(open('e.p','rb')))
print(c.T(),c.p(),c.sn,view(c.e),c.P[1]['x'],c.P[1]['z'],c.P[2]['x'],c.P[2]['z'])
c.sn=(c.sn+15)//16*16
for i in range(64):
    c.step()
    if i%2: print(c.T(),i%16,'%.5f'%c.p(),[round(v,3) for v in view(c.e)[1:]])
c.e.close()
