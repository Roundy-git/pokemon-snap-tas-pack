from drv import *
P1,P2,P3=0x6030,0x8d30,0xba30
tag,kc,Tm,cl=sys.argv[1],*map(int,sys.argv[2:5]); d=D('g1'+tag,'S0',secs=100)
while d.k<kc:
    if d.k<7: d.step('',0,60)
    elif d.k<9: d.step('A',0,0)
    elif d.k<12: d.step('C_Right R')
    else: d.step('R')
for i in range(3): d.step('C_Left R')
while d.k<kc+16: d.step('R')
w=hit(d,P2,Tm,tol=.03,mx=75,late=45)
if w:
    d.sx=d.sy=0
    while d.k<cl: d.step('R')
    print(d.info()); d.save('T1'+tag)
    for i in range(3): d.step('C_Left R')
    while d.k<cl+18: d.step('R')
    print(d.info()); d.save('T1L'+tag)
    while d.k<165: d.step('R')
    print([v for v in d.ev if v[1]==P2+0 or v[1]==0x8d30]); print(d.info())
d.e.close()
