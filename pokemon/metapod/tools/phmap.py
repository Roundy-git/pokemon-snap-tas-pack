import sys; sys.argv=['x','1','1']
from fin import *
from sa import eye
x=G0[3]; e=eye(x['m'],x['cp'],x['y']); from multiprocessing import Pool
def f(a): return a,climb(e,pose(a[0],a[1],37,142),W0,P0,60,random.Random(1))[0]
if __name__=='__main__':
    with Pool(4) as p: r=dict(p.map(f,[(a,b) for a in range(0,40,4) for b in range(0,40,2)]))
    print('l1\\l3',list(range(0,40,2)))
    for a in range(0,40,4): print(a,[r[a,b]-4000 for b in range(0,40,2)])
