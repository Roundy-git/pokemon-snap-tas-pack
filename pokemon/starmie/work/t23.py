from B import *
import pickle,time,random
w=int(sys.argv[1]); src=int(sys.argv[2]); lo,hi=int(sys.argv[3]),int(sys.argv[4]); random.seed(w*100+src+int(sys.argv[5])); e=Biz('t23_%d'%w,secs=90); e.step(); t0=time.time(); R=[]
while time.time()-t0<55:
    a=random.randint(0,30); ln=random.randint(lo,hi); gap=random.randint(0,30); m=random.randint(0,ln)
    on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); e.load('/srv/bz/w/R%d.State'%src); log=[]
    for n in range(195):
        e.step(('R' if n in on else '')+(' Z' if n>=100 else ''),-100 if 50<=n<76 else 0,100 if 50<=n<84 else 0)
        if n>=172: 
            c=cart(e); s={k[1]:(v['anim'],v['at'],v['yaw'],v['p']) for k,v in stars(e).items() if k[0]==121}; log.append((n,c['T'],c['eye'],c['lat'],s,c['at']))
    R.append(((src,a,m,gap,ln),log))
e.close(); pickle.dump(R,open('t23_%d_%d.p'%(src,w),'wb'))
