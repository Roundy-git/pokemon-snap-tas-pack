import sys; sys.path[:0]=['/tmp/w/bz','/tmp/mg']
import pickle; from o6 import *; from ph import *
terrain(False); R=[]
for f in ('o6_ride2hit_2.p','o6_ride1hit_1.p'):
    st,na,pose,DM,B=pickle.load(open(f,'rb'))
    for v,q in B[:4]: r=ev6(q,st,na,pose,DM); R.append((r[0],r[1][0]))
print(prun([photo(*a) for v,a in R])); print([int(v) for v,a in R])
