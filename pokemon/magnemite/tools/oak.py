from sg2 import *
c=Run('oak','kf1_17983165217'); e=c.e; n0=len(c.log); k=0; os.makedirs('/tmp/w/oak',exist_ok=True)
def st_(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y); c.log.append((b,x,y))
def snap():
    global k; e.shot(S+'po%02d.png'%k); k+=1
st_('Z',n=4); snap()
st_(n=62); st_('Start',n=2); st_(n=50); snap(); st_(y=-80,n=2); st_(n=12); snap(); st_('A',n=2); st_(n=70); snap()
for i in range(8): st_('A',n=2); st_(n=58); snap()
c.keep('oak1'); print(len(c.log)-n0); e.close()
