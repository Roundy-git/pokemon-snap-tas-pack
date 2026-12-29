from G import *
g=P('root'); e=g.e; R={}
def rec(s):
    for q in pokes(e,(1,)):
        d=e.w(q['o']+0x48); t=e.w(d+0x4c); R[(AI.get(q['anim']),round(q['at'],1))]=[e.rf(d+0x1c+4*i) for i in range(3)]+[e.rf(t+4*i) for i in range(2,18)]
g.on=rec
for n,k in(('H0',420),('I4',200)):
    g.load(n); ride(g,k)
pickle.dump(R,open('root.p','wb')); e.close()
for a in range(10):
    ks=sorted(k for k in R if k[0]==a); print(a,len(ks),[(k[1],[round(v,1) for v in R[k][:3]]) for k in ks[::12]])
print(R[ks[0]])
