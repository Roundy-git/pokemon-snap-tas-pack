from rl import *
import pickle
e=Biz('oa4',secs=110); e.step(); e.load('/srv/bz/w/oa3.State'); e.log=[]
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
for k in range(4):
    st('A',n=2); st(n=66); e.shot('/tmp/pt%02d.png'%k); print(k,e.n,flush=True)
st(n=120); e.shot('/tmp/pt17.png'); e.save('/srv/bz/w/oa4.State'); pickle.dump(e.log,open('oa4.p','wb')); e.close()
