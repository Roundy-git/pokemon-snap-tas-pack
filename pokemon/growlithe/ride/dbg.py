from spawn import *
s,i,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); g=G('db%d'%sd,55); g.load(s); q=cand(bytes(g.z),i,sd,n=1,secs=9)[0]; print(q[1],q[3],q[4],len(q[2])); play(g,q[2])
seen=''; O=OFFW[5]
def f():
    global seen
    I=[(hex(t['id']),t['st'],round(t['p'][0]-O[0]),round(t['p'][1]),round(t['p'][2]-O[1])) for t in g.items()]; P=[(hex(m['an'] or 0),m['tg']) for m in g.mons((0x406,)) if abs(m['x']-O[0]-PL[i][0])<50]; k=str([a[1] for a in I])+str(P)
    if k!=seen: print(round(g.last,3),I,P)
    seen=k
stall(g,q[3]+40,f,20); print([(m['id'],round(m['x']-O[0]),round(m['z']-O[1])) for m in g.mons()]); g.e.close()
