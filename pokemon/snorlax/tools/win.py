from sl import *
W=[]
for i in(1,2,3):
    M,r=pickle.load(open(f'/tmp/w/ev_{i}.p','rb'))
    W+=[(m,a) for m,a in zip(M,r) if a['score']>=4080]
P=[mk(at_x(m[0]),None,*m[1:]) for m,a in W]; P2=[mk(at_x(m[0]),None,*m[1:],b=snor) for m,a in W]
R=prun(P+P2+P); n=len(W)
for i,(m,a) in enumerate(W):
    p=P[i]; f=struct.unpack('>7f',p[4:32]); E=f[1:4];A=f[4:7]; d=[A[j]-E[j] for j in range(3)]
    print([S(R[i+k*n]) for k in range(3)],'m',m,'\n  eye',E,'at',A,'hex',p[8:32].hex(' ',4),'yaw',math.degrees(math.atan2(d[0],d[2])),'pitch',math.degrees(math.asin(d[1]/20)),'levelprog',f[0],'t',getpk(p,2))
pickle.dump(P,open('/tmp/w/win.p','wb'))
d=[struct.unpack('>f',snor[20+4*j:24+4*j])[0]-struct.unpack('>f',snor[8+4*j:12+4*j])[0] for j in range(3)]; print('his yaw',math.degrees(math.atan2(d[0],d[2])),'pitch',math.degrees(math.asin(d[1]/20)))
def size(c,t): s=int((int(((.2+.8*(min(c,768)-4)/764)*1000+5)/10)*10*(int(c/t*10000+.5)/10000)+5)/10)*10; return s
for c,t in((814,978),(816,978),(817,978),(814,974),(814,975),(814,914)): print(c,t,round(c/t,4),size(c,t))
