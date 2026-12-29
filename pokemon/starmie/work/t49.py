from B import *
import pickle,time,random
w=int(sys.argv[1]); src=int(sys.argv[2]); random.seed(w*77+int(sys.argv[3])); K2=int(sys.argv[4]); e=Biz('t49_%d'%w,secs=75); e.step(); t0=time.time(); R=[]
PRE=None
while time.time()-t0<52:
    if PRE is None or len(R)%14==0:
        pa=random.randint(0,25); pm=random.randint(8,40-pa); PRE=(pa,pm); e.load('/srv/bz/w/R%d.State'%src)
        for n in range(42): e.step('R' if pa<=n<pa+pm else '')
        e.save('/srv/bz/w/N%d.State'%w)
    ln=random.randint(66,76)-pm; b=random.randint(42,70); c=random.randint(1,ln); g=random.randint(0,25)
    on=set(range(pa,pa+pm))|set(range(b,b+c))|set(range(b+c+g,b+g+ln)); e.load('/srv/bz/w/N%d.State'%w); log=[]
    for n in range(42,194):
        e.step(('R' if n in on else '')+(' Z' if n>=100 else ''),-100 if 50<=n<78 else 0,100 if 50<=n<K2 else 0)
        if n>=187:
            c_=cart(e); s={k[1]:(v['anim'],v['at'],v['yaw'],v['p']) for k,v in stars(e).items() if k[0]==121}; log.append((n,c_['T'],c_['eye'],c_['lat'],s,c_['at']))
    R.append(((src,tuple(sorted(on)),K2),log))
e.close(); pickle.dump(R,open('t49_%s_%d.p'%(sys.argv[3],w),'wb')); print(w,len(R))
