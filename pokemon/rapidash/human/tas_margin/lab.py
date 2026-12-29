import struct,math,numpy as np
def lab(b):
    E=np.array(struct.unpack('>6f',b[8:32])); ya=math.atan2(E[3]-E[0],E[5]-E[2]); L=[struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]) for k in range(6)]; L=[l for l in L if l[0]>>19==78]
    be=[math.atan2(l[2]-E[0],l[4]-E[2]) for l in L]; o=sorted(range(len(L)),key=lambda k:-be[k]); N=['?']*len(L)
    for j,k in enumerate(o): N[k]='LMR'[j] if len(L)==3 else str(j)
    return ya,math.asin((E[4]-E[1])/20),N
