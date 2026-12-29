import r1; from f2 import *
M=sys.argv[1]; os.environ['HOLD']='28,8,0,'+M; e=start('hv2'+M,'V6_5_28_6'); e.go(); hold(e,0)
print('M',M,'end hold T',T(e),struct.unpack('>2i',e.rd(0x80382c14,8)))
y=54 if M!='0' else 0; e.go('C_Up',2,0,y); 
for k in range(14): e.go('',2,0,y); y=min(80,y+9); print(T(e),[round(v,3) for v in ret(e)],round(ang(cam(e))[1],3),struct.unpack('>2i',e.rd(0x80382c14,8)),end=' ')
e.close()
