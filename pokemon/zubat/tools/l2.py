import pickle,struct,numpy as np
L=pickle.load(open('ride.p','rb'))
r=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read(); D=0x800AE6E4-0x5a094; o=lambda a:a-D
idx=struct.unpack('>b',r[o(0x800AE4E4)+40:][:1])[0]; print('zubat idx',idx,'type',struct.unpack('>h',r[o(0x800AE744)+2*idx:][:2]))
print(struct.unpack('>f2I',r[o(0x800ac690):][:12]))
for x in L[::40]:
    if x[1]>2830 and x[1]<3900: print(x[1],x[2],x[3],round(x[4],4),[round(c) for c in x[5]],'eye',[round(c) for c in x[6][:3]],[ (z['beh'],round(z['at']),z['fl']) for z in x[7]])
