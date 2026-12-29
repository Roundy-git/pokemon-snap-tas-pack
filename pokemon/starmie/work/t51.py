from t33 import *
import glob
from collections import Counter
c=Counter(); d=Counter()
for f in glob.glob('t25_*.p')+glob.glob('t4[012]_*.p'):
    for o in pickle.load(open(f,'rb'))[2]:
        S={}
        for x in mons_of(o[0]):
            if x['id']==121:
                for k in(1,2,3):
                    q=np.linalg.norm(PT[k]-OFF6-np.array(x['pos']),axis=1)
                    if q.min()<1: S[k]=(int(q.argmin()),x['time'])
        if len(S)==3: c[tuple(round((S[k][1]-tmx(S[k][0])+40)%80-40,1) for k in(2,3))]+=1
print('real photos (swim2,swim3) offsets',c)
for f in glob.glob('t49_*.p')+glob.glob('t38_*.p'):
    for par,l in pickle.load(open(f,'rb')):
        r=[]
        for q in l:
            if len(q[4])==3 and q[1]>=7684: k=int(np.linalg.norm(PT[2]-np.array(q[4][2][3]),axis=1).argmin()); r.append(round((q[4][2][1]-tmx(k)+40)%80-40,1))
        d[tuple(sorted(set(r)))]+=1
print('per ride, values over the last steps',d)
