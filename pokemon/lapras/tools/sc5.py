import sys; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from oracle import *; import pickle
Z=pickle.load(open('/srv/lp/fin5.p','rb'))
for i,(z,r) in enumerate(zip(Z,prun([z[1] for z in Z],n=4))): print(i,z[0][0],[round(v,5) for v in z[4]],r['score'],r['same'],r['clr'][:5],r['tot'][:5])
