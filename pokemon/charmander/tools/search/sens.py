from rr import *
import struct,math
O4=np.array([-7000.,0,1000]); wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
for n,fs in (('MS0_7_6701',['sw_MS0_7_6701_81.p','sw_MS0_7_6701_82.p']),('W2_7_6628',['sw_W2_7_6628_21.p','sw_W2_7_6628_1.p','sw_W2_7_6628_2.p']),('R0_7_t0',['sw_R0_7_t0_1.p','sw_R0_7_t0_23.p']),('W2_7_6647',['sw_W2_7_6647_3.p'])):
    q=np.frombuffer(pickle.load(open(n+'.p','rb'))[4],cr.SM).copy(); q[0]['ty']=.12; q[0]['dl']=8; P={}
    while q[0]['T']<6386: cr.run(q,1); P[int(q[0]['T'])]=(mons(q[0]),eyeS(q),float(q[0]['p']))
    seen=set()
    for f in fs:
        for r in pickle.load(open(f,'rb')):
            b=r[7]; M=[struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]) for k in range(6)]; J=[m for m in M if (m[0]>>13)&63==8]
            if not J: continue
            j=round(J[0][1]); 
            if j in seen or not 36<=j<=42: continue
            seen.add(j); e=np.array(struct.unpack('>3f',b[8:20]))+O4; T=[t for t in P if any(m[4]==8 and round(m[5])==j for m in P[t][0])][0]; S,Es,_=P[T]; R_=[]
            for s in S:
                k=min(range(6),key=lambda i:math.hypot(M[i][2]+O4[0]-s[0],M[i][4]+O4[2]-s[2])); m=M[k]; R_.append((m[2]+O4[0],m[3],m[4]+O4[2],m[5],s[4],m[1]))
            v=lambda E,X:round(pano(E,X)[0]); jy=[(a[0],a[1],a[2],b_[3] if a[4]==8 else a[3],a[4],a[5]) for a,b_ in zip(S,R_)]
            print(n,'frame',j,'T',T,'best shot',max(x[0] for g in fs for x in pickle.load(open(g,'rb')) if any((struct.unpack('>I',x[7][0x20+24*k:0x24+24*k])[0]>>13)&63==8 and round(struct.unpack('>f',x[7][0x24+24*k:0x28+24*k])[0])==j for k in range(6))),'real',v(e,R_),'sim',v(Es,S),'sim+eye',v(e,S),'sim+eye+jumper yaw',v(e,jy),'eye d',np.round(e-Es,1),'jyaw',[round(wr(b_[3]-a[3]),3) for a,b_ in zip(S,R_) if a[4]==8])
