from drv import *
d=D('t2',secs=100)
while d.k<96: 
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    elif d.k<15: d.step('C_Right R')
    else: d.step('R')
d.save('A96')
for i in range(3): d.step('C_Left R')
while d.k<116: d.step('R')
print(d.info()); d.save('A116'); t=time.time(); C=throw(d,1780,2780,205); print(d.info(),time.time()-t)
if C: 
    d.save('A3'); 
    while d.k<230: d.step('R')
    print(d.info()); print(d.ev[8:])
d.e.close()
