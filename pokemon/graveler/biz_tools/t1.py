import sys; sys.path.insert(0,'/srv/bz'); import tr,pickle
H=[l.strip('\n').split('|') for l in open('/srv/bz/w/rk.csv.in')]; H=[(b.strip(),int(x),int(y)) for f,b,x,y in H if int(f)>=2560]
T={}
for x in (10,11,12,13,14,15):
    for y in (0,8,-8):
        q=list(H); q[10]=('Z',x,y); T[f'x{x}y{y}']=q
for y in(53//2,27,28): q=list(H); q[10]=('Z',12,y); q[11]=('Z',0,y); T[f'x12Y{y}']=q
ph,lg=tr.run('/srv/bz/w/yk.State',2560,T,'t1',t=100); pickle.dump((ph,T),open('/srv/bz/w/t1.p','wb'))
for k,p in ph.items(): open(f'/srv/bz/w/t1_{k}.ph','wb').write(p)
