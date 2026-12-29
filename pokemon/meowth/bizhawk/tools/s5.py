import math
from s4 import *; import random
T={'n':pulse(nud(X,Y))}
b=[(f,x,y) for f,x,y in nud(X,Y) if f>Zf]
import itertools
opt={'-x':(-16,0),'+x':(16,0),'-y':(0,-16),'+y':(0,16),'-x-y':(-16,-16),'-x+y':(-16,16),'+x-y':(16,-16),'+x+y':(16,16)}
for k,(x,y) in opt.items():
    for d,n in((3,3),(6,6),(9,9)): T[f'{k}{n}']=pulse([(f,x,y) for f in range(Zf-d,Zf-d+n)]+b)
ph,lg=tr.run('/srv/bz/w/m2.State',S,T,'s5',t=170,movie='/srv/bz/w/m2.bk2')
b0=(tr.view(E(r['ph'][0]))); O={}
for k in ph: v=tr.view(E(ph[k])); O[k]=((v[0]-b0[0])/-.0003125,(v[1]-b0[1])/.0001875); print(k,'%.3f %.3f'%(O[k][0]-136,O[k][1]+98),E(ph[k])[:3]==E(ph['n'])[:3],end=' | ')
pickle.dump((O,ph),open('/tmp/bk/s5.p','wb'))
from oracle import setf
p=ph['n']; e=E(p); y0,p0=tr.view(e); L=[(random.uniform(-.6,.6),random.uniform(-.6,.6)) for _ in range(900)]+[(0,0)]
def at(a,c): y=y0-.0003125*a; q=p0+.0001875*c; return (e[0]+20*math.cos(q)*math.sin(y),e[1]+20*math.sin(q),e[2]+20*math.cos(q)*math.cos(y))
R=prun([setf(p,8,*e[:3],*at(a,c)) for a,c in L]); print()
g=[(a,c) for (a,c),s in zip(L,R) if s['score']>=4520]; print(len(g),R[-1]['score']); print([(round(a,2),round(c,2)) for a,c in g][:60])
