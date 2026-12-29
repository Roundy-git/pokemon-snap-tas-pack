import os; os.environ['STSO']='/srv/st/st2.so'
from b5 import *
C.setph.argtypes=[d_,d_]; C.settw.argtypes=[dp,dp]
s0=min((s for s in spots(5) if s[1]==0),key=lambda s:abs(s[0]-.0814))
def j7(a):
    lat,tl,th,kk,q=a; C.setlat(lat-.02,lat+.02); C.settw((d_*3)(*tl),(d_*3)(*th)); return (lat,tl,th,kk),job3((5,s0,kk,[4.47-.03]*3,[4.47+.03]*3,q,2.,5e-4))
if __name__=='__main__':
    A_=[(lat,tl,th,kk,q) for lat in (.4,.5,.6) for tl,th in (((54,0,60),(63,94,94)),((54,20,60),(63,30,94)),((0,20,60),(94,30,94)),((75,20,60),(94,30,94)),((20,20,60),(30,30,94))) for kk in ((0,0,1),) for q in range(8)]
    with mp.Pool(4) as p: r=p.map(j7,A_,1)
    B={}
    for k,x in r:
        if k not in B or x[0]>B[k][0]: B[k]=x
    for k,x in sorted(B.items(),key=lambda a:str(a[0])): v=x[4]; print(k,round(x[0]),'phi%.2f az3 %.2f d%.0f az1 %.2f'%(v[1]%6.283,v[16],v[19],v[14]%6.283),'yaw',[round(a%6.283,2) for a in v[8:11]],'t',[round(a%94) for a in v[11:14]],'view %.2f %.2f'%(v[6]%6.283,v[7]),x[7][3::5])
