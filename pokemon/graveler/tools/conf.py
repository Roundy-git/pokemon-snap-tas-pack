import sys,json; sys.argv=['x','{"seed":1,"mode":"real","tag":"c"}']
from gopt import *; import glob
def ph(p):
    E=eye(p[0],p[1],p[2]); D=D_of(p); an,t=KEYS[p[6]]; return photoE(E,p[4],p[5],[(an,t,*d) for d in D])
if __name__=='__main__':
    P=[]
    for k in(41,42,43,8):
        for r in pickle.load(open(glob.glob('/tmp/w/cma_K%d_*.p'%k)[0],'rb'))[:25]: P.append((k,r[1],r[2]))
    o=prun([ph(p) for _,_,p in P])
    for (k,s,p),x in zip(P,o): print(k,s,x['score'],x['same'],KEYS[p[6]][1],[round(float(v),4) for v in p[:6]])
