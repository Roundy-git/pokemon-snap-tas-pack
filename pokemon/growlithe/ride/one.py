from g import *
g=G('r2',300); g.load('egg1'); t0=time.time(); n=0; last=None; thr=0
g.step('A'); 
while time.time()-t0<100:
    c=g.cart(); p=c['blk']+c['m']
    if n%50==0 and p<4.42: print(n,p)
    g.step('R' if p>4.4052 else ''); n+=1
    if p>4.86 or n>900: break
g.save('p486'); print('end',p,len(g.inp),n,'err',g.last); g.e.close()
