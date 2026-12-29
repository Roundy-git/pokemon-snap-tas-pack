import sys; sys.path[:0]=['/tmp/w/bz']; from biz import *; import pickle
pre=pickle.load(open('pre.p','rb'))[0]; o=[x for x in pickle.load(open('k/win.p','rb')) if x['p']['pit']==-.0365][0]
e=Biz('full'); t0=time.time(); PH=0x800B0598
for g in (0,1):
    e.load('/srv/bz/w/orig0.State') if g else None
    break
log=pre+o['log']
for i,(b,x,y) in enumerate(log): e.step(b,x,y)
for _ in range(20): e.step()
n=e.rd(PH,8*0x3a0); print('match',[n[i*0x3a0:(i+1)*0x3a0]==o['ph'][-1] for i in range(8)],len(log),time.time()-t0)
e.save('/srv/bz/w/end.State'); pickle.dump(e.log,open('full.p','wb'))
# end the course
def tap(b,n=60,x=0,y=0): e.step(b,x,y); e.step(b,x,y); [e.step() for _ in range(n)]
def sh(k): e.shot('/srv/bz/w/end_%s.png'%k)
tap('Start',40); sh('a'); tap('',20,0,-80); sh('b'); tap('A',60); sh('c')
for i in range(8): tap('A',60); sh('d%d'%i)
pickle.dump(e.log,open('full2.p','wb')); print(e.n,time.time()-t0); e.close()
