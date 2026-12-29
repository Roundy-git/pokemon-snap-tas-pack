from pg import *
# tag T0 yaw pitch pd [smooth start]
tag,T0,yw,pt,pd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); out=sys.argv[6]
e=Biz('q_'+out,secs=70); e.load('/srv/bz/w/%s_1380.State'%tag); e.c={}; e.log=[]; n=1380; sx=sy=0.; O=0x8020e6b8
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1],g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
ph0=e.rd(PH,20*0x3a0); Y=[]; ix=iy=0; rec=None; C=[]; tr=[]
while n<T0+34:
    n+=1; y,p=cur(); ey=(yw-y+math.pi)%(2*math.pi)-math.pi; ep=pt-p
    if n<=T0-6 and n>1392 and n%2==1:
        if abs(ey)<.1: ix=max(-40,min(40,ix-ey*30))
        if abs(ep)<.1: iy=max(-40,min(40,iy+ep*30))
        f=lambda v:0 if abs(v)<.0014 else math.copysign(min(50,14+max(0,abs(v)-.004)*150),v); x=f(-ey); yy=f(ep)
        sx=x if abs(x)<abs(sx)<22 else sx+max(-10,min(10,x-sx)); sy=yy if abs(yy)<abs(sy)<22 else sy+max(-10,min(10,yy-sy))
    b=''
    if T0<=n<T0+3: b='A'
    if n>=T0+1: b=(b+' Z').strip()
    if n>=T0+pd-1: b='Z'
    if n>=T0+pd: b='Z A'
    if n>T0+pd+2: b='Z'
    if n>T0-24 and n%4==0: tr.append((n,round(y,3),round(p,3),round(sx),round(sy)))
    if n==T0: C=[round(v,3) for v in (y,p)]
    e.step(b,round(sx),round(sy)); Y.append(round([q for q in pokes(e,(16,)) if q['obj']==O][0]['P'][1],1) if n>=T0 else 0)
    c=e.rd(PH,20*0x3a0)
    if c!=ph0 and rec is None:
        i=next(i for i in range(20) if c[i*0x3a0:(i+1)*0x3a0]!=ph0[i*0x3a0:(i+1)*0x3a0]); rec=c[i*0x3a0:(i+1)*0x3a0]; m=n
        q=struct.unpack('>6f',rec[8:0x20]); break
pickle.dump((sys.argv,e.log,rec),open('q_%s.p'%out,'wb')); e.close()
from sim import prun
if rec is None: print(out,'no photo',C,(sx,sy)); sys.exit()
print(tr,'\n',out,sys.argv[2:6],'cur',C,'stick',round(sx),round(sy),'photo+',m-T0,'z',round(q[2],1),'yaw',round(math.atan2(q[3]-q[0],q[5]-q[2]),3),'pit',round(math.asin((q[4]-q[1])/20),3),[[round(v,1) for v in struct.unpack('>I5f',rec[0x20+24*j:0x38+24*j])[1:5]] for j in range(3)],'SCORE',prun([rec])[0])
