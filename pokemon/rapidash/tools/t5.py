from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
tag,k1,k2,X,Z,Tc,st=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]; d=D('t5'+tag,st,secs=100); d.lt=160 if st=='C3a' else 154
while d.k<k1: d.step('R')
for i in range(3): d.step('C_Right R')
while d.k<k2: d.step('R')
for i in range(3): d.step('C_Right R')
while d.k<k2+17: d.step('R')
print(d.info())
C=throw(d,X,Z,Tc,mx=72,late=30,tol=.06)
if C:
    d.save('C5'+tag)
    while d.k<296: d.step('R')
    print(d.info()); print(d.ev[-8:])
d.e.close()
