from gfast import *
random.seed(3); P=[];V=[]
while len(P)<240:
    mt=random.uniform(.25,.85); cp=random.choice([0,0,random.random()*.3]); E=eye(mt,cp,random.uniform(91,109)); th=math.atan2(E[0]-RC[0],E[2]-RC[1])+random.uniform(-1,1); D=ring(th)
    for d in D: d[3]=random.uniform(0,6.28)
    m=min(D,key=lambda d:math.dist(d[:3],E)); yaw=math.atan2(m[0]-E[0],m[2]-E[2])+random.uniform(-.2,.2); pit=random.uniform(-.05,.2); si=random.randrange(len(KEYS)); m[3]=yaw+math.pi+random.uniform(-.3,.3)
    s=score(feval(E,yaw,pit,si,D),D,yaw)
    if s[0]<4500: continue
    P.append(photoE(E,yaw,pit,[KEYS[si]+tuple(d) for d in D])); V.append((s,feval(E,yaw,pit,si,D)))
r=prun(P); df=[a['score']-v[0][0] for a,v in zip(r,V)]; print(sorted(df)[::12]); print(sum(abs(x)<=10 for x in df),len(df))
for a,v in list(zip(r,V))[:6]: print(a['score'],a['same'],[a['clr'][i] for i in GR],[a['tot'][i] for i in GR],v[0][:2],v[1].tolist())
dc=[a['clr'][g]-v[1][i][3] for a,v in zip(r,V) for i,g in enumerate(GR)]; print('clr diff',np.mean(dc),np.std(dc))
