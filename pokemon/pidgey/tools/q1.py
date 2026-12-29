from pg import *
T0,yw,pt,zd,pd=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); tag='S2'
e=Biz('q%d_%d_%d'%(T0,pd,yw*100),secs=55); e.load('/srv/bz/w/S2_1440.State'); e.c={}; n=1440; sx=sy=0; O=0x8020e6b8
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
ph0=e.rd(PH,20*0x3a0); R=[]; Y=[]; it=[]
while n<T0+34:
    n+=1; y,p=cur(); x=yy=0
    if n<T0:
        ey=(yw-y+math.pi)%(2*math.pi)-math.pi; ep=pt-p; x=max(-60,min(60,-ey*260)); yy=max(-60,min(60,ep*260))
    sx+=max(-12,min(12,x-sx)); sy+=max(-12,min(12,yy-sy))
    b=''
    if T0<=n<T0+2: b='A'; vw=(y,p,view(e)) if n==T0 else vw
    if n>=T0+zd: b=(b+' Z').strip()
    if n>=T0+pd and (n-T0-pd)%4<2: b='Z A'
    e.step(b,int(sx),int(sy)); d=[q for q in pokes(e,(16,)) if q['obj']==O][0]; Y.append((n-T0,round(d['P'][1],1)))
    o=e.w(0x8004A9E8+16)
    if o>>24==0x80: it.append((n-T0,[round(v) for v in pos(e,e.w(o+0x48))[0]]))
    c=e.rd(PH,20*0x3a0)
    if c!=ph0:
        for i in range(20):
            r=c[i*0x3a0:(i+1)*0x3a0]
            if r!=ph0[i*0x3a0:(i+1)*0x3a0]:
                q=struct.unpack('>6f',r[8:0x20]); R.append((n-T0,round(q[2],1),round(math.atan2(q[3]-q[0],q[5]-q[2]),3),round(math.asin((q[4]-q[1])/20),3),[round(struct.unpack('>f',r[0x20+24*j+8+4:0x20+24*j+16])[0],1) if 0 else [round(v,1) for v in struct.unpack('>I5f',r[0x20+24*j:0x38+24*j])[2:5]] for j in range(4)]))
        break
print(sys.argv[1:],'aim',vw); print(' e y',Y[::1]); print(' apple',it[::2]); print(' photo',R); e.close()
