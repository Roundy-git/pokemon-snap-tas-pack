from ph import *
c=Ctl('chk','/srv/bz/w/n200.State',{}); c.load(pickle.load(open('t2.p','rb')))
r=c.e.rd(0x800B0598,0x3a0*2)
for j in range(2):
    q=r[0x3a0*j:]; print(q[:8].hex(),struct.unpack('>6f',q[8:32]))
    for i in range(6): 
        w=struct.unpack('>I5f',q[0x20+24*i:0x38+24*i]); print('  ',w[0]>>19,[round(v,1) for v in w[1:]])
for q in pokes(c.e,(41,88,89,1,132)): print({k:(hex(v) if k in('fl','o','u','anim','pf') else v) for k,v in q.items()})
c.e.close()
