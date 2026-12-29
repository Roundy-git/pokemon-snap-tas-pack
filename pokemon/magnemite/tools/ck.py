from o9 import *
terrain(False); S=Sc((.106,.075,1.4,0.),SPAWN); n,ld,J,ar,fl=S.run([(1e9,1.571,0,0)],.075); print(n,ld,J,fl)
for k in (160,200,240,280,320,360): print(k,CT[k][3:5].round(3),[[round(float(v),1) for v in O3[k,i,:3]]+[int(O3[k,i,5])] for i in range(3)])
