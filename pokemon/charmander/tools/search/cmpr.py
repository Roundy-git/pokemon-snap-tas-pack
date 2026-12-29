from rr import *
import struct,math
O4=np.array([-7000.,0,1000]); n=sys.argv[1]; wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
q=np.frombuffer(pickle.load(open(n+'.p','rb'))[4],cr.SM).copy(); P={}; q[0]['ty']=.12; q[0]['dl']=8
while q[0]['T']<6372: cr.run(q,1); P[int(q[0]['T'])]=(mons(q[0]),eyeS(q),float(q[0]['p']))
seen=set()
for f in sys.argv[2:]:
    for r in pickle.load(open(f,'rb')):
        b=r[7]; M=[struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]) for k in range(6)]; J=[m for m in M if (m[0]>>13)&63==8]
        if not J: continue
        j=round(J[0][1]); 
        if j in seen or j<36: continue
        seen.add(j); e=np.array(struct.unpack('>3f',b[8:20]))+O4; a=np.array(struct.unpack('>3f',b[20:32]))+O4; d=a-e; ya,pi=math.atan2(d[0],d[2]),math.asin(d[1]/np.linalg.norm(d))
        T=[t for t in P if any(m[4]==8 and round(m[5])==j for m in P[t][0])][0]; S=P[T]
        MM=[(m[2]+O4[0],m[3],m[4]+O4[2],m[5],(m[0]>>13)&63,m[1]) for m in M]; w,o=pano(e,MM); ws,os_=pano(S[1],S[0])
        print('jump frame',j,'sim step',T,'shot',r[0],'aim %.3f %.3f'%(ya,pi),'| real places: pano %.0f aim %.3f %.3f clr %s tot %s'%(w,o[1],o[2],o[4:10].astype(int),o[10:16].astype(int)),'| sim %.0f aim %.3f clr %s'%(ws,os_[1],os_[4:10].astype(int)))
        print('    eye real-sim',np.round(e-S[1],2)); 
        for m in MM:
            k=min(range(6),key=lambda i:math.hypot(S[0][i][0]-m[0],S[0][i][2]-m[2])); s=S[0][k]; print('    mon',k,'d',np.round([m[0]-s[0],m[1]-s[1],m[2]-s[2]],1),'yaw %.2f'%wr(m[3]-s[3]),'anim',m[4],s[4],round(m[5]-s[5],1))
