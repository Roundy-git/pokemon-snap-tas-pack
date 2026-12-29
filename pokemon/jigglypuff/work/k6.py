from jp import *
g=JG('k6',85); g0=['r_4758_7','r_4756_6.5','r_4756_7.5','r_4758_5.5','r_4756_8','r_4760_5']; O={}
for s in g0:
    g.load(s); m0=(g.T(),round(g.z.m,4),round(g.z.yaw,2))
    while g.T()<4978: g.step('Z' if g.T()>4900 else '')
    g.save('yk6')
    for wt in (4,6,8):
        g.load('yk6')
        for _ in range(wt): g.step('Z')
        T0=g.T(); m=g.z.m; g.step('A Z')
        for _ in range(8): g.step('Z')
        b=bytes(g.e.rd(0x800B0598,0x3a0)); o=[]
        for i in range(3): q=b[0x20+24*i:0x38+24*i]; w=struct.unpack('>I',q[:4])[0]; o.append(((w>>13)&63,(w>>8)&31,w&255,*struct.unpack('>5f',q[4:])))
        O[s,wt]=(o,b,T0,m); print(s,m0,T0,round(m,4),wt,[(x[0],round(x[3],1)) for x in o],np.round(struct.unpack('>3f',b[8:20]),1),flush=True)
pickle.dump(O,open('st/k6.p','wb')); g.e.close()
