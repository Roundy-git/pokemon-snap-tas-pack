import r1; from f2 import *
e=start('q3','V6_8_31_6'); e.go(); hold(e,3925); e.go('C_Up',2); e.go('',8)
def tg(): 
    c=cam(e); t=[e.rf(0x80382c1c+4*i) for i in range(3)]; d=[t[i]-c[i] for i in range(3)]; return 'ret y%.3f p%.3f'%(math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))), [round(v,3) for v in ang(c)],T(e),struct.unpack('>2i',e.rd(0x80382c14,8))
print(tg())
for k in range(5): e.go('',2); print('0',tg())
for k in range(8): e.go('',2,0,40); print('y40',tg())
for k in range(6): e.go('',2,-40,0); print('x-40',tg())
for k in range(4): e.go('',2); print('0',tg())
e.go('A',2); print('A',tg())
for k in range(14): e.go('Z',2); print('Z',tg())
e.close()
