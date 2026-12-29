# compare a real photo record with the simulator at the same moment
from judge import *; from score import prun
tag=sys.argv[1]; X=pickle.load(open('PH_%s.p'%tag,'rb')); R=pickle.load(open('aim_%s.p'%tag,'rb'))
import struct
def mons_(b): 
    o=[]
    for i in range(12):
        w,*f=struct.unpack('>I5f',b[0x20+24*i:0x38+24*i])
        if w>>19==59: o.append(((w>>13)&63,*[round(v,2) for v in f]))
    return o
from aimA import runa; from seqA import seq
w=ld(tag)
for p,q in X[:3]:
    print('REAL',q['score'],q['clr'][:3],q['tot'][:3],'cam',[round(v,2) for v in struct.unpack('>6f',p[0][8:32])]); M=mons_(p[0])
    for m in M: print('   ',m)
    r=R[p[2]]; S=seq(r[0][1],r[1]); b=None
    for T in range(len(S)-1,len(S)+4):
        z=runa(w,(S+[(0x2000,0,0)]*9)[:T]); e=sum(min([abs(v.at-m[1]) for v in z.v if v.an==m[0]]+[30]) for m in M)
        if b is None or e<b[0]: b=(e,z,T)
    z=b[1]; print('  SIM step',b[2],'of',len(S),'cam',[round(v,2) for v in list(z.c.eye)+list(z.c.at)]); 
    for v in z.v: print('     ',v.an,round(v.at,1),round(v.x,1),round(v.y,1),round(v.z,1),round(v.yaw,2))
    e=struct.unpack('>6f',p[0][8:32]); y=math.atan2(e[3]-e[0],e[5]-e[2]); pt=math.atan2(e[4]-e[1],math.hypot(e[3]-e[0],e[5]-e[2])); i=[i for i,v in enumerate(z.v) if v.an==6][0]
    s=prun([recA(z,y,pt,i)],n=1)[0]; print('  sim record in game scorer, real aim:',s['score'],s['clr'][:3],s['tot'][:3])
