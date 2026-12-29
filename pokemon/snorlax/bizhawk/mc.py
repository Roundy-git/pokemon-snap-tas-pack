from neu2 import *
import random; random.seed(31337)
G=[(random.gauss(359,2.5),random.gauss(0,.3),random.gauss(0,.3)) for _ in range(12000)]
r=[best(a) for a in prun([shot(358.98+(x-358.98),-3.26-.0625*(x-358.98-.3)+d,.77+q,25.) for x,d,q in G],n=2)]; pickle.dump((G,r),open('/tmp/w/bz/mc.p','wb'))
