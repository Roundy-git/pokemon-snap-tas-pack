import sys; sys.path[:0]=['/tmp/w/emu','/srv/st']
from oracle import *; import pickle
R=[pickle.load(open('/srv/st/X_%s.p'%t,'rb'))['photo'] for t in sys.argv[1:]]
for t,x in zip(sys.argv[1:],prun(R)): print(t,{k:v for k,v in x.items() if k!='img'} if len(str(x))<900 else (x['score'],x['clr'],x['tot']))
