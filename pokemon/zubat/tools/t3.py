import sys; sys.argv=['t1.py','f2_a.p','1','40','60','.5']
from t1 import *
from oracle import prun
q=np.array([610,600,540,151.2,61.7,.18,.47,11,99,0,39.6]); L.setlim(0,len(RAIL)-1)
o=[]; 
for ph in range(32):
    q[7]=ph; v,x,w=score(2,q); o.append((ph,round(v),w[2].tolist())); 
print(*o,sep='\n')
Q=[]
for ph in (8,9,10,11,12,13): q[7]=ph; Q.append(photo(2,q))
for ph,r in zip((8,9,10,11,12,13),prun(Q,n=2)): print(ph,r['score'],r['same'],r['clr'][:3],r['wide'][:3],r['ctr'][:1],r['tot'][:1])
