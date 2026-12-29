from run5 import *
from cl import view
import sys
yt=float(sys.argv[1]); c=int(sys.argv[2]); x=pickle.load(open('C_6.p','rb')); P=L('lm%d'%(int(abs(yt)*10)+100*c),'/srv/bz/w/C_6.State',90); P.lt=x[1]; R=[]
if c: P.step('C_Left' if c==1 else 'C_Right'); P.wait(18)
P.aimat(yt,-.6,P.T()+30)
while gp(P)<4.885 and P.T()<6169+520:
    E,y,p=aim(P.e); dx=wr(yt-y); P.step('',int(max(-70,min(70,-dx*900))) if abs(dx)>.01 else 0,-72)
    if not R or P.T()-R[-1][0]>=16: v=view(P.e); R.append((P.T(),gp(P),y,p,v[1],v[2]))
print('yaw',yt,'c',c); [print('T%d p%.4f aim %.3f %.4f view %.3f %.4f'%r) for r in R]; P.e.close()
