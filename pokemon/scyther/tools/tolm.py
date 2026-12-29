import bsim,numpy as np
for T1 in (50,60,68,80,92,100):
    g=[]
    for up in np.arange(30,64,2.):
        row=''
        for lat in np.arange(-30,31,5.):
            y,a,n=bsim.aim(T1,[bsim.X0+lat,bsim.YH+148.5+bsim.CO+up,bsim.Z0]); h=bsim.sim([(T1,y,a,'a')],T1+130)[1]; row+=str(len(h))
        g.append(row)
    print(T1); print('\n'.join(g))
