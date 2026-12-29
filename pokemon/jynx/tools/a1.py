from rd import *
e=Biz('a1',secs=110); e.load('/srv/bz/w/cvB.State'); e.c={}
L=ride(e,[(6500,'C_Down'),(6560,'C_Down'),(6620,'C_Down'),(6990,'C_Left'),(7040,'C_Left')],7560,saves={6480:'/srv/bz/w/j6480.State'})
e.close(); pickle.dump(L,open('/srv/bz/j/a1.p','wb')); last=None
for i,S in enumerate(L):
    k=[(j[3],j[4]) for j in S['j']]
    if k!=last or i%40==0: last=k; y,p=view(S); print(S['T'],round(S['p'],4),round(S['lat'],2),[round(v,1) for v in S['eye']],round(y,2),round(p,2),[(j[0],round(j[1],1),j[2],hex(j[3]),j[4]) for j in S['j']])
