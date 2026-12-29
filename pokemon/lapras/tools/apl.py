from sim import *
C=0x100
A=[dict(tag='a%d'%i,mp=[[3.5082,6,2,C]],lb=l,blkend=6) for i,l in enumerate([[[1800,1804,128]],[[1804,1808,128]],[[1822,1826,128]],[[1800,1804,128],[1900,1904,128]],[[1806,1810,128],[1912,1916,128]],[[1800,1804,64]],[[1820,1824,64]],[]])]
A.append(dict(tag='aU',mp=[[3.5082,6,3,0x800]],blkend=6)); A.append(dict(tag='aD',mp=[[3.5082,6,3,0x400]],blkend=6))
for a,(L,ev) in zip(A,many(A)):
    b,r=summ(L,ev); print(a['tag'],a['lb'] if 'lb' in a else '',b[4],b[5],[(x[0],x[1][0],x[2],x[4]) for x in r if x[0]>=3])
    d=[r for r in L if r['ls'] in (1800,1840,1880,1920,1960,2000,2100,2200)]; print('   ',[(x['ls'],x['i'],round(x['hid'],2)) for x in d])
