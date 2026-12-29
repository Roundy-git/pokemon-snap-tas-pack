import sys; i=int(sys.argv[1]); sys.argv=['x','1','1']
from jo import *
c=((-200,100,700)); T=time.time()
for j in range(i,80,4):
    scene(c,((0,(j*.5)%38.5),(1,(j*.5)%40),(0,0.0),(1,31.0)))
print(i,time.time()-T)
T=time.time()
for k in range(20): scene(c,((0,float(k)),(1,17.0),(0,3.0+i),(1,31.0)))
print('compose',(time.time()-T)/20)
