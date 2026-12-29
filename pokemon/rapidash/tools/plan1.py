from rl import *; import numpy as np
from rs import PATH
p2=PATH[1]; best=[]
for ta in range(5,40,3):
    E=np.array([77+3*ta*.87+10,416-ta*.27,693+3*ta*.5+5])
    for pit in np.arange(-.05,.6,.03):
        if pit>.03+.02*max(0,ta-4)*1.0: continue
        for yaw in np.arange(.7,1.4,.05):
            d=np.array([math.sin(yaw)*math.cos(pit),math.sin(pit)+.035,math.cos(yaw)*math.cos(pit)]); v=50*d/np.linalg.norm(d)+np.array([2.6,-.27,1.4])
            S=simthrow(E+v*.5,v,1,200)
            for j in np.nonzero(S[:,3])[0]:
                T=ta+j+1; P=p2[min(int(T)-2+0,len(p2)-1)]
                if np.linalg.norm(P[:3]-S[j][:3])<590: best.append((T,ta,round(pit,2),round(yaw,2),S[j][:3].round().tolist(),P[[0,2]].round().tolist())); break
best.sort(); print(len(best)); [print(b) for b in best[:12]]
