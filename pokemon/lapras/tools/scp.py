import os; os.environ.update(ARP_SKIP='1',NOPAR='1',NOVI='1',RSPF='1')
import sys; sys.path[:0]=['/srv/lp','/tmp/w/emu']
from oracle import *; import pickle
Z=pickle.load(open('/srv/lp/play_%s.p'%sys.argv[1],'rb'))
for i,(z,r) in enumerate(zip(Z,prun([z[1] for z in Z],n=2))): print(i,z[0],z[5],z[6],[round(v,5) for v in z[4]],r['score'],r['same'],r['clr'][:6],r['tot'][:6])
