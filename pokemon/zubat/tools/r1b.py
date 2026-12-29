from r1 import *
e=start('r1b'+sys.argv[1],'S11_31_1_8'); out=[]
for a in sys.argv[2:]:
    a=[float(x) for x in a.split(',')]; r,last=run(e,'S11_31_1_8',*a,save='r1_'+sys.argv[1]); out.append(r); print('   low y',[q for q in last.get('LOW',[])[::4]][-6:],'HL',[q for q in last['HL'][::4]][-6:],flush=True)
e.close()
from oracle import prun,getpk
for r,o in zip(out,prun(out,n=2)): print(struct.unpack('>I',r[0x20:0x24])[0]>>19,o['score'],o['same'],o['clr'][:3],o['wide'][:3],[[round(v,1) for v in getpk(r,i)] for i in range(5)],[struct.unpack('>I',r[0x20+24*i:0x24+24*i])[0]>>19 for i in range(5)])
