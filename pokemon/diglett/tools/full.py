import pickle,sys; sys.path.insert(0,'/srv/bz'); import tr
from snapio import dec
H=pickle.load(open('hum.p','rb'))[:3380]; A=pickle.load(open('A20.pk','rb'))[0]; pre,v2,O=pickle.load(open('s3.pk','rb')); c,p=O[7,4]; b,x,y=dec(v2)
S=[('Z A' if 23<=i<25 else 'Z',x+(c[i][0] if i<len(c) else 0),y+(c[i][1] if i<len(c) else 0)) for i in range(31)]
L=list(H)+list(A)+list(pre)+S; pickle.dump((L,p,S),open('full.p','wb')); print(len(H),len(A),len(pre),len(L)); print(S)
tr.make_bk2('/srv/bz/w/part.bk2',L+[('',0,0)]*60)
