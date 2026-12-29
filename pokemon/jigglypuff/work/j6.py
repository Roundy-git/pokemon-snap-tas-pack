from jp import *
g=JG('t6',112); g.load(sys.argv[1]); last={}; t0=time.time(); d='C_Left'; lt=-99
while time.time()-t0<95 and g.T()<4420:
    # hold the cart in block 3 with view turns
    if g.z.m>.15 and g.z.turn==0 and g.z.t-lt>=18: g.e.step(d); lt=g.T(); d={'C_Left':'C_Right','C_Right':'C_Left'}[d]
    else: g.e.step('')
    M=g.jm()
    for m in M:
        if m[0]==39 and last.get(m[1])!=m[2]: last[m[1]]=m[2]; print(g.T(),m[1],m[2],round(m[3],2),[round(v,1) for v in m[4]],round(time.time()-t0),flush=True)
print(g.T(),[(m[1],m[2],round(m[3],2),[round(v,2) for v in m[4]],round(m[5],3)) for m in M if m[0]==39]); g.e.close()
