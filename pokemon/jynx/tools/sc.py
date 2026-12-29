import sys; sys.path[:0]=['/tmp/w/emu']
from oracle import *; import glob
O=[o for f in sys.argv[1:] for o in pickle.load(open(f,'rb'))]; 
for (n,p),z in zip(O,prun([o[1] for o in O],n=3)): print(n,z['score'],z['clr'][:2],z['tot'][:2])
