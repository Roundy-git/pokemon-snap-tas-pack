from rl import *
import pickle
e=Biz('oa3',secs=110); e.step(); e.load('/srv/bz/w/oa2.State'); e.log=[]
def st(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y)
for k in range(17):
    st('A',n=2); st(n=66); e.shot('/tmp/pr%02d.png'%k); print(k,e.n,flush=True)
st(n=120); e.shot('/tmp/pr17.png'); e.save('/srv/bz/w/oa3.State'); pickle.dump(e.log,open('oa3.p','wb')); e.close()
