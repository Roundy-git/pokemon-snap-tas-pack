from sg2 import *
c=Run('oak3','oak2'); e=c.e; k=50
def st_(b='',x=0,y=0,n=1):
    for _ in range(n): e.step(b,x,y); c.log.append((b,x,y))
def snap():
    global k; e.shot(S+'pp%02d.png'%k); k+=1
for i in range(9): st_('A',n=2); st_(n=68); snap()
st_(n=120); snap(); c.keep('oak3'); print(len(c.log)); e.close()
