from op import *
s,m,o=sys.argv[1],float(sys.argv[2]),sys.argv[3]; b=sys.argv[4] if len(sys.argv)>4 else ''
g=G('fw'+o,55); g.load(s); n=0
while g.z.m<m and n<500: g.step(b); n+=1
while g.last>.02 and n<520: g.step(b); n+=1
g.save(o); print(o,n,g.z.m,g.last,[(m['id'],hex(m['an']) if m['an'] else 0,round(m['x']-OFFW[5][0]),round(m['z']-OFFW[5][1])) for m in g.mons()]); g.e.close()
