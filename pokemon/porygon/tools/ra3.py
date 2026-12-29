import sys; F,T=sys.argv[1],int(sys.argv[2])
from ra import *
p=pickle.load(open(F,'rb'))[T]; Y=[-.45+.01*i for i in range(9)]; Q=[.13+.01*i for i in range(9)]
D={(a,b):s for s,a,b,*_ in grid(p,Y,Q)}
print(F,T,'yaw',[round(y,2) for y in Y]); 
for t in Q: print(round(t,2),[D[(round(y,4),round(t,4))] for y in Y])
