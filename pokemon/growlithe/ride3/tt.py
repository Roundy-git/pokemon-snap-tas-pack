from toss import *
def j(a): return toss(wb(open('st/w_d0.wb','rb').read()),*a)
with mp.Pool(4) as p:
    for r in p.map(j,[(0x8000,-350,-1750,8,1),(0x8000,-500,-1100,8,2),(0x8000,-500,-900,8,3),(0x4000,-650,-900,8,4)]): print(r)
