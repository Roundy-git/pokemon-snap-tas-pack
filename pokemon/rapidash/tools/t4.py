from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
kc=int(sys.argv[1]); X,Z,Tc=map(int,sys.argv[2:5]); d=D('t4'+sys.argv[5],secs=100)
while d.k<kc: 
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    elif d.k<15: d.step('C_Right R')
    else: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<kc+17: d.step('R')
hit(d,P2,int(sys.argv[6])); k1=d.k
C=throw(d,X,Z,Tc,mx=72,late=45,tol=.07)
if C:
    d.save('C3'+sys.argv[5]); 
    while d.k<228: d.step('R')
    print(d.info()); print(d.ev[8:]);
d.e.close()
