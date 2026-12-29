from spawn import *; from ds import *
s,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); c0=int(sys.argv[4]) if len(sys.argv)>4 else 0
g=G('hold'+o,50); g.load(s); stall(g,n,None,0,c0)
while g.last>.02: g.step('')
g.save(o); w=world(g); open('st/w_%s.wb'%o,'wb').write(bytes(w)); print(g.z.m,g.z.di,g.z.turn,dsc(w)); g.e.close()
