from G import *
g=P('k0'); g.load('J1a'); stall(g,lambda:g.T>2545,pr=0); g.save('K0'); print(g.desc()); 
stall(g,lambda:g.T>2620,pr=0); g.save('K1'); print(g.desc()); g.e.close()
