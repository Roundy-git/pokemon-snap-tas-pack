import sys,pickle; sys.path[:0]=['/tmp/w','/tmp/w/emu','/srv/bz/s']
from oracle import *; R=[]
O=pickle.load(open(sys.argv[1],'rb'))
for o,z in zip(O,prun([o[3] for o in O],n=1)): print(sys.argv[1],o[0],z['score'],z['clr'][:3],[round(v,5) for v in o[2]],flush=True)
