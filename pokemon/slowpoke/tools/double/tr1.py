from snipe import *
b=SB('tr1','da_try.State',secs=60); L=pickle.load(open('da_try.pk','rb')); s=b.st(); print(s['T'],s['m'],[round(v) for v in s['G']])
for k in range(90):
    b.step(); s=b.st()
    if k%4==0 or k>45 and k<62: print(k,s['T'],[(o&0xffffff,round(P[0]+s['W'][0],2),round(P[1]+s['W'][1],2),round(P[2]+s['W'][2],2)) for o,P in items(b.e)])
b.e.close()
