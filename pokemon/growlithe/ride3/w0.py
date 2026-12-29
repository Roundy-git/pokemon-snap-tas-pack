from ds import *
g=G('w0',50); g.load(sys.argv[1]); print(g.last if hasattr(g,'last') else '',g.z.m); w=world(g); print(gsc(g)); print(dsc(w)); print([hex(m['fl']) for m in mons3(g)],[tuple(round(a-b,1) for a,b in zip(m['cx'],m['loc'])) for m in mons3(g)]); print(g.items()); g.e.close()
