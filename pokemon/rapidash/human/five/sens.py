from gsc import *
import sys
def table(base,Ks,items):
    """best over photo moments Ks (p moves .0008 per step as in the game while zoomed)"""
    J=[];lab_=[]
    for nm,ch in items:
        for K in Ks:
            c=list(base); 
            for i,d in ch.items(): c[i]+=d
            c[5]+=.0008*(K-base[4]); c[4]=K; J.append(c); lab_.append(nm)
    g=G(J,ny=5,dy=.012); o={}
    for n,K,x in zip(lab_,[K for _ in items for K in Ks],g): o.setdefault(n,[]).append((x,K))
    for n,v in o.items(): print('%-14s'%n,max(v),[x for x,_ in v])
if __name__=='__main__':
    b=eval(sys.argv[1]); Ks=eval(sys.argv[2]); which=sys.argv[3]
    I={'M':[('mid %+d'%d,{0:d}) for d in (-28,-16,-8,-4,4,8)],'R':[('right %+d'%d,{1:d}) for d in (-4,-2,-1,0,1,2,4)],'L':[('left idx %+d'%d,{3:d}) for d in (1,2,3,4,6)],'P':[('p %+.3f'%d,{5:d}) for d in (-.02,-.01,.01,.02)]+[('la %+.1f'%d,{6:d}) for d in (-.4,.4)]}
    table(b,Ks,sum([I[w] for w in which],[]))
