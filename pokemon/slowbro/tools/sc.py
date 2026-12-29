import sys,os; os.environ['ARP_SKIP']='1'; import pickle,math,struct; from op import *
def aim(p,dy,dp,):
    e=struct.unpack('>6f',p[8:0x20]); D=[e[i+3]-e[i] for i in range(3)]; Y=math.atan2(D[0],D[2])+dy; T=math.asin(max(-1,min(1,D[1]/20)))+dp
    return setf(p,0x14,e[0]+20*math.cos(T)*math.sin(Y),e[1]+20*math.sin(T),e[2]+20*math.cos(T)*math.cos(Y))
