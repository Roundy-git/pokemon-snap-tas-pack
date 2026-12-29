import pickle,struct,numpy as np
L=pickle.load(open('ride.p','rb'))
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read(); D=0x800AE6E4-0x5a0ac+16+8  # table row0 zero (24b)
D=0x800AE6E4+24-0x5a0ac
o=lambda a:a-D
idx=struct.unpack('>h',r[o(0x800AE4E4)+40*2:][:2])[0]; print('zubat idx',idx,'type',struct.unpack('>h',r[o(0x800AE744)+2*idx:][:2]))
a=o(0x800AD4B8); 
for i in range(67):
    v=struct.unpack('>I',r[a+0:a+4]); 
print(r[a:a+48].hex())
import re
S=[]
for i in range(0,67*0x100,4):
    if struct.unpack('>I',r[a+i:a+i+4])[0]==41: print('41 at',i, r[a+i:a+i+60].hex())
seen={}
for x in L:
    for z in x[7]:
        k=(z['u'],z['beh'])
        if z['fl']==0 and k not in seen: seen[k]=[x,z]; print('spawn beh',z['beh'],'T',x[1],'block',x[3],'p',round(x[4],4),'cart',[round(c) for c in x[5]],'pos',round(z['x']),round(z['y']),round(z['z']),'at',z['at'],hex(z['anim']))
for k in seen:
    z=[(x[1],q) for x in L for q in x[7] if (q['u'],q['beh'])==k and q['fl']==0]
    print(k,len(z),'T',z[0][0],z[-1][0],'at',[q['at'] for t,q in z[:6]],z[60][1]['at'],[ (t,round(q['x']),round(q['y']),round(q['z']),round(q['yaw'],2)) for t,q in z[::25]])
