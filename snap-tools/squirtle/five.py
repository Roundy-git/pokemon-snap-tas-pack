from oraclev import *; from geo2 import cart,g,region,BAD
import numpy as np, pickle
import math,random,time,sys
I=[0,3,4,5]; eye0=struct.unpack('>3f',base[8:20]); at0=struct.unpack('>3f',base[20:32]); P0=[getpk(base,i) for i in I]
gr=lambda x,z:(g(x/100,z/100+40)[0]*100,g(x/100,z/100+40)[1])
print('ground check',[(round(p[2]),round(gr(p[1],p[3])[0])) for p in P0],'eye cart y',round(eye0[1]))
print('dist',[round(math.dist((p[1],p[3]),(eye0[0],eye0[2]))) for p in P0])
yaw0=math.atan2(at0[0]-eye0[0],at0[2]-eye0[2]); pit0=math.asin((at0[1]-eye0[1])/20)
main0=P0[0]; el0=math.atan2(main0[2]+60-eye0[1],math.dist((main0[1],main0[3]),(eye0[0],eye0[2])))
def build(t,cp,rot,D,scale=1.0):
    c=cart(t,cp); E=(c[0],c[1]+100,c[2]-4000); p=base; Q=[]
    for i,q in zip(I,P0):
        dx,dz=(q[1]-eye0[0])*scale,(q[3]-eye0[2])*scale; x=E[0]+dx*math.cos(rot)+dz*math.sin(rot); z=E[2]-dx*math.sin(rot)+dz*math.cos(rot)
        h,s=gr(x,z)
        if s!='7f4c00' or not(x>-1000 and z<600): return None
        Q.append((i,x,h,z,q[4]+rot))
    for i,x,h,z,y in Q: p=setpk(p,i,x,h,z,y%(2*math.pi))
    m=Q[0]; el=math.atan2(m[2]+60-E[1],math.dist((m[1],m[3]),(E[0],E[2]))); pit=pit0+el-el0; yaw=yaw0+rot
    p=setf(p,8,*E,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    if D:
        q0=p[0x20:0x38]; p=p[:0x38]+q0+p[0x50:]; h,s=gr(*D); p=setpk(p,1,D[0],h,D[1],math.atan2(E[0]-D[0],E[2]-D[1])%(2*math.pi),t=11.5)
    return p,yaw,E
if __name__=='__main__':
    random.seed(int(sys.argv[1])); N=int(sys.argv[2]); ph=[];meta=[];t0=time.time(); tries=0
    DS=[(x*100,z*100-4000) for x in np.arange(-17,-8,.5) for z in np.arange(36,56,.5) if g(x,z)[1]=='7f4c00' and region((x*100,0,z*100,g(x,z)[1]))=='bankF']
    while len(ph)<N and tries<3e6:
        tries+=1; t=random.uniform(1.0,1.45); cp=random.choice([0,.25,.5,.75,1]); D=random.choice(DS); c=cart(t,cp)
        a=math.atan2(D[0]-c[0],D[1]+4000-c[2]); rot=a-yaw0+math.radians(random.uniform(-17,17))
        b_=build(t,cp,rot,D)
        if b_: ph.append(b_[0]); meta.append((round(t,3),cp,round(math.degrees(rot)),D,[round(x) for x in b_[2]]))
    print('made',len(ph),'tries',tries,time.time()-t0)
    if ph:
        r=prun(ph,n=3); pickle.dump((meta,r,ph),open(f'/tmp/w/five_{sys.argv[1]}.p','wb'))
        R=sorted(zip([x['score'] for x in r],range(len(r))),reverse=True)
        vis=sum(x['clr'][1]>=4 for x in r); print('D visible',vis,'of',len(r),time.time()-t0)
        for s,i in R[:10]: print(s,'same',r[i]['same'],'D clr/tot',r[i]['clr'][1],r[i]['tot'][1],meta[i],'main',r[i]['px'][0])
        for s,i in [(s,i) for s,i in R if r[i]['clr'][1]>=4][:12]: print('5th:',s,'same',r[i]['same'],'D clr/tot',r[i]['clr'][1],r[i]['tot'][1],meta[i],'main',r[i]['px'][0],'others',[r[i]['clr'][j] for j in(3,4,5)])
