import sys; sys.argv=['x']
from F import *
import time
R=pickle.load(open('trk_B3_95_2.p','rb')); 
for it in (20,200):
    t=time.time(); x=job((R[120],7,0,1,it)); print(it,time.time()-t,x)
