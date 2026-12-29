from z6 import *
UV=((fl*2)*3).in_dll(AL,'UV')
def cmp(z,t=''):
    g=AL.gout(C.byref(z)); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; 
    # UV belongs to the last aim tried: set same aim in picture
    M=scene(z); e=tuple(a-b_ for a,b_ in zip(z.c.eye,z.c.vel)); s,m=compose('cave',z.c.blk,M,e); b=val(z,y,p,True); r=fast(s,e,at_of(e,y+.04 if 0 else y,p),m)
    print(t,round(g),round(b[0]),[(r.clr[i],r.tot[i]) for i in range(3)],[(round(UV[i][0]),round(UV[i][1])) for i in range(3)],[(round(math.hypot(v.x-e[0],v.z-e[2])),round(math.atan2(v.x-e[0],v.z-e[2])-y,2),round((v.yaw-math.atan2(v.x-e[0],v.z-e[2]))%6.283,2),round(v.at,1)) for v in z.v])
cmp(B[-1],'old'); cmp(B[0]); cmp(B[1]); cmp(B[2])
z=cpw(B[-1])
