from recp import *; import sys
for n in 'river river3 cave cave3 valley beach'.split():
    k=0;pr=None;o=[]
    for f,d in frames(n):
        r=parse(d); v=struct.unpack('>f',r['pl'][0x58:0x5c])[0]
        if v!=0 or r['moveTime']>0:
            o.append((f,r['T'],round(r['moveTime'],5),round(v,4),struct.unpack('>f',r['pl'][0x5c:0x60])[0])); k+=1
        if k>=8: break
    print(n,o)
