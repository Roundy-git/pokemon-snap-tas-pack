from r1 import *
# save state just before the throw stage and dump the eye path
e=start('f1','S11_31_1_8'); r,last=run(e,'S11_31_1_8',3923,3970,.071,.455,4017,.06,.461)
pickle.dump((TR,last,r),open('f1.p','wb')); print(TR[:6],TR[-3:]); 
import zb; from oracle import getpk
off=np.array([1000,0,6000.])
for i in range(1,4):
    p=np.array(getpk(r,i)[1:4])-off; 
    for j in range(3): d=np.linalg.norm(zb.PA[j][:,:3]-p,axis=1); k=int(d.argmin()); print(i,'HL HR LOW'.split()[j],k,round(float(d[k]),1))
e.close()
