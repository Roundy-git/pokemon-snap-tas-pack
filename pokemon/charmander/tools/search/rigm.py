import sys; sys.path.insert(0,'/tmp/w/emu')
from refine import *
from oracle import prun,setf; import struct
from verc import PH,FL,O4
def recm(E,yaw,pit,M,order=None):
    E=np.array(E)-O4; A=E+20*np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)]); p=setf(PH,8,*E,*A)
    for k in range(12):
        if k<len(M): x,y,z,yw,an,t=M[k]; m=struct.pack('>I5f',(4<<19)|(an<<13)|FL.get(an,0),t,x-O4[0],y-O4[1],z-O4[2],yw)
        else: m=struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*k]+m+p[0x38+24*k:]
    return p
def real(L,n=2):
    """L: results from simplan-like tuples (score,plan,(T,p,o,M)); game score"""
    J=[]
    for r in L:
        T,p,o,M=r[2]; M=list(M); m=M.pop(int(o[3])); M=[m]+M; J.append(recm(eye_p(p),o[1],o[2],M))
    return prun(J,n=n)
if __name__=='__main__':
    L=distinct(sorted(pickle.load(open(sys.argv[1],'rb')),key=lambda b:-b[0]),int(sys.argv[2]))
    for r,o in zip(L,real(L)): print('sim %.0f game scorer %d same %d'%(r[0],o['score'],o['same']),o['clr'][:6],o['tot'][:6],desc(r)[:60])
