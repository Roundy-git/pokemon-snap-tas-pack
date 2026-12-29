from pg import *
s=int(sys.argv[1]); L=pickle.load(open('/tmp/w/hit4_%d.p'%s,'rb')); inp=L[0][5]; e=Biz('cl%d'%s,secs=57); e.load('/srv/bz/w/D1a%d.State'%s); n=1536; O={0x8020c838:'c',0x8020e6b8:'e'}
tf=L[0][1][0][0]
for k in range(114):
    n+=1; b,x,y=inp[k]
    if n>tf+2:
        e.c={}; cy,cp=view(e); x=int(max(-70,min(70,(cy-2.55)*250))); y=int(max(-70,min(70,(.05-cp)*250)))
    e.step(b,x,y)
    if n%2==0 and n>=tf-6: e.shot('/srv/bz/w/clip/%d_%04d.png'%(s,n))
e.c={}; print(n,[(O.get(p['obj']),[round(v) for v in p['P']]) for p in pokes(e,(16,))]); e.close()
