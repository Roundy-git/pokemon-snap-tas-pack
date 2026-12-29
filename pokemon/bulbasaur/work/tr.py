from G import *
tag,st,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); g=P('tr'+tag); g.load(st); L=[]
g.on=lambda s:L.append(full(s)) if s.T%4<2 else 0; T0=g.T; stall(g,lambda:g.T>T0+n); pickle.dump(L,open('log_%s.p'%tag,'wb')); g.e.close()
