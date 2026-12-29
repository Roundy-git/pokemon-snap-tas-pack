import sys; sys.path.insert(0,'/tmp/w/emu'); import os; os.environ['ARP_SKIP']='1'
from oracle import *
for k in '01':
    o,s=pickle.load(open('/tmp/w/gust%s.p'%k,'rb')); print(o[-1][0],[ (q[0],[round(z) for z in q[1]],round(q[2],2),round(q[3],2)) for q in o[80:170:10]])
    R=[s['ph2'][i*0x3a0:(i+1)*0x3a0] for i in range(14)]; R=[r for r in R if struct.unpack('>I',r[0x20:0x24])[0]>>19==16 or struct.unpack('>I',r[0x38:0x3c])[0]>>19==16]
    for p,r in zip(R,prun(R)):
        q=[]
        for i in range(4):
            w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]; q.append((w>>19,'sp',(w>>8)&31,(w>>16)&7,'pose',w&255,hex(w),[round(z,1) for z in getpk(p,i)]))
        print(r['score'],r['same'],r['clr'][:4],r['tot'][:4],[round(z) for z in struct.unpack('>3f',p[8:0x14])],q)
