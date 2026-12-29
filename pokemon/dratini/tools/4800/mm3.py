import sys; A0=sys.argv; sys.argv=['x']
from mm2 import *
E0=(-5287.5,-96.9,-656.8)
def job(a):
    T,sh,x,z=a; d=T-7732+sh; FR[a]=([E0[0]+2*d,E0[1]+.4*(T-7732),E0[2]+1.4*d],54+.5*(T-7732),25.2+.4*(T-7732)); r=g2((x,z,a,241,219)); return a,r[1]
if __name__=='__main__':
    P=mp.Pool(4); J=[(T,sh,x,z) for T in(7732,7734,7736) for sh in(-6,0,6,12) for x,z in((-5239.9,-374.3),(-5246,-378),(-5234,-370),(-5240,-381))]
    for a,r in P.map(job,J,chunksize=2): print(a,round(r[0]),[round(float(q),3) for q in r[1:]])
