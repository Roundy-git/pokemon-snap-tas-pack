import sys; sys.path[:0]=['/tmp/w/emu','/srv/st']
from oracle import *; import math
P0=open('/srv/st/p_b4.bin','rb').read()[:0x3a0]
def photo(E,yaw,pit,mons,base=P0,an={0:0,1:0}):
    d=[20*math.cos(pit)*math.sin(yaw),20*math.sin(pit),20*math.cos(pit)*math.cos(yaw)]; p=setf(base,8,*E,*(E[i]+d[i] for i in range(3)))
    for i in range(12):
        b=struct.pack('>I5f',(120<<19)|(an[mons[i][4]]<<13),mons[i][5],mons[i][0],mons[i][1],mons[i][2],mons[i][3]%6.283185307) if i<len(mons) else struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*i]+b+p[0x38+24*i:]
    return p
if __name__=='__main__':
    r=prun([photo((0,3500.,0),0,0,[(0,3500-172,500,math.pi+k*math.pi/12,0,0.)]) for k in range(13)])
    print([(x['score'],x['clr'][0],x['tot'][0]) for x in r])
