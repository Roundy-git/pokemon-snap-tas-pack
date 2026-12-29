from drv import *
kc=int(sys.argv[1]); X,Z,Tc=map(int,sys.argv[2:5]); d=D('t3'+sys.argv[5],secs=100)
while d.k<kc: 
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    elif d.k<15: d.step('C_Right R')
    else: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<kc+17: d.step('R')
print(d.info()); C=throw(d,X,Z,Tc,mx=72,sl=12) if 0 else throw(d,X,Z,Tc,mx=72)
if C:
    d.save('B3'+sys.argv[5]); 
    while d.k<235: d.step('R')
    print(d.info()); print(d.ev[8:])
d.e.close()
