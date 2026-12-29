from cm import *
E=RD; print(E.shape,E[::max(1,len(E)//12)].round(2))
S=E[(E[:,3]>.15)&(E[:,3]<.6)]; C_=sorted({tuple(int(round(v/100)*100) for v in e[:3]) for e in S}); print(len(C_),C_)
# map of allowed ground around
for z in range(400,2200,60): print(z,''.join('#' if grd(1,x,z)[0] else str(min(9,max(0,int(grd(1,x,z)[1]/30)))) for x in range(-1900,300,40)), [ (round(e[0]),round(e[3],2)) for e in E if abs(e[2]-z)<12 and e[4]==.5][:2])
