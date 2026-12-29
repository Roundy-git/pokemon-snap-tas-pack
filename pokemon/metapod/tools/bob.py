import sys; w=sys.argv[1]; sys.argv=['x','1','1']
from live import *
log,r=pickle.load(open('Y1.r','rb')); g=Live('bb'+w,100); O=[]
for u in log: g.do(*u); O.append((raw(g.e)['eye'][1],g.S.z.eye[1],g.S.z.vibph,g.S.z.m,g.S.z.cp,u[0]))
pickle.dump(O,open('bob.p','wb')); g.e.close()
for i in range(0,len(O),20): a=O[i]; print(i,round(a[0],3),round(a[1],3),round(a[0]-a[1],4),round(a[2],3),a[5])
