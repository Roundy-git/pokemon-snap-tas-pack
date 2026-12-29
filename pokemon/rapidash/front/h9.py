from drv import *
# h9.py tag state y1 k1 : look left (yaw up) until k1, then come back to the throw aim 1.08,-.17
tag,st,y1,k1=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); yw,pt=1.08,-.17; d=D('h9'+tag,st,secs=60); L=[]; b=0
while d.k<250:
    if d.k in(212,216): d.save('W%s%d'%(tag,d.k))
    L.append((d.k,d.E.copy(),d.PV.copy(),d.aim,d.c['blk']+d.c['p'],d.c['lat']))
    if d.k<k1: d.steer(y1,pt,'',mx=78,gain=300)
    elif not b: d.steer(yw,pt,'',mx=78,gain=250); b=abs(yw-d.aim[0])<.05
    else: dy=yw-d.aim[0]; dp=pt-d.aim[1]; d.step('',-math.copysign(17,dy) if abs(dy)>.0035 else 0,math.copysign(8,dp) if abs(dp)>.002 else 0)
print(tag,[(l[0],round(l[4],3),round(l[5],3),round(l[3][0],2),round(l[3][1],2)) for l in L[::9]]); pickle.dump(L,open('h3_%s.p'%tag,'wb')); d.e.close()
