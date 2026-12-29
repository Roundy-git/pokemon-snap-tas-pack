import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
P=[(t,pickle.load(open(f'/tmp/w/nb_{t}.p','rb'))) for t in sys.argv[1:] if os.path.exists(f'/tmp/w/nb_{t}.p')]; P=[p for p in P if p[1][1]]
for (t,p),x in zip(P,prun([p[1][1] for p in P])): print(t,x['score'],x['same'],x['clr'][:6],'t',round(struct.unpack('>f',p[1][0x24:0x28])[0],2))
