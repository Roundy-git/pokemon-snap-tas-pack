# real photos (nothing re-aimed) from a saved moment after the last apple, with their inputs: rsw.py state tag "[kA]" "[yaw]" "[pit]"
from ph import *; import struct
st,tag=sys.argv[1:3]; KA,Y,PI=map(eval,sys.argv[3:6]); d=D('rs'+tag,st,secs=112); R=[]; T=time.time()
for kA in KA:
    for y in Y:
        for p in PI:
            if time.time()-T>66: break
            d.load(st); d.sx=d.sy=0
            while d.k<kA-18: d.steer(y,p,'',mx=75,sl=12,gain=420)
            while d.k<kA: d.step('Z',0,0)
            d.step('Z A',0,0); d.step('Z A',0,0)
            for i in range(6): d.step('Z',0,0)
            R.append((kA,y,p,bytes(d.e.rd(0x800B0598,0x3a0)),list(d.inp)))
d.e.close(); O=prun([r[3] for r in R],n=2); R=[(o['score'],o['same'],o['clr'][:3])+r for r,o in zip(R,O)]; pickle.dump(R,open('rsw_%s.p'%tag,'wb'))
for r in R: E=struct.unpack('>6f',r[6][8:32]); print(r[:2],'main',(r[0]-r[1])//2,r[2],'photo',r[3],'want',r[4:6],'aim %.3f %.3f'%(math.atan2(E[3]-E[0],E[5]-E[2]),math.asin((E[4]-E[1])/20)),'locked' if r[6][1]&0x20 else 'free')
