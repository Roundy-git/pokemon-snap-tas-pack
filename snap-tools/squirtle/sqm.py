import sys,math,struct
src=open('/mnt/project-files/snap-tools/squirtle/m.py').read().split("if __name")[0]; exec(src)
def g(x,z):  # block1-frame*? units global/100 ; y in units
    r=ground(x,z)
    if not r or r[2]==0: return (0,'none')
    A,B,Cc,D,s=r; return (-(A*x+B*z+D)/Cc, s[2:-2].rjust(6,'0'))
BAD={'007f66','337fb2'}
def launch(x,y,z,yaw):
    """x,y,z global*100"""
    v=150*.033; dx=math.sin(yaw)*19.8; dz=math.cos(yaw)*19.8
    for _ in range(200):
        x+=dx; z+=dz; h,s=g(x/100,z/100); h*=100
        y+=v; v-=9.8*.033
        if v<0 and y<h: return x,h,z,s
    return x,h,z,s
