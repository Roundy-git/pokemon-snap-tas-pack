from T import *
n=sys.argv[1]; B=int(sys.argv[2]); g=G('w0',60); inp,par,ev=pickle.load(open('st/%s.p'%n,'rb')); print(len(inp),par,ev)
g.load(par); g.ev=dict(ev)
for x in inp[:len(inp)-B]: g.step(*x)
g.ev=dict(ev); g.save('D'+n[1:]); print(g.T,ev[3][0]); g.e.close()
