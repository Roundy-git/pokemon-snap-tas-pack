from sg2 import *
c=Run('oak2','oak1'); e=c.e; n0=len(c.log); k=30
def st_(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y); c.log.append((b,x,y))
def snap():
    global k; e.shot(S+'pp%02d.png'%k); k+=1
st_('B',n=2); st_(n=40); st_('B',n=2); st_(n=40); snap(); st_(y=-80,n=2); st_(n=14); st_(y=-80,n=2); st_(n=14); snap(); st_('A',n=2); st_(n=70); snap()
for i in range(11): st_('A',n=2); st_(n=68); snap()
st_(n=60); snap(); c.keep('oak2'); print(len(c.log)-n0,len(c.log)); e.close()
