from c3 import *
t=time.time(); G={1:(1050,-250,200),2:(890,1340,85)}
c=C3('k3',G); c.load(pickle.load(open('i2.p','rb'))); p=P3(c); left_pair(c,p); turn_to(c,p,1.6)
wrap=lambda a:(a+math.pi)%(2*math.pi)-math.pi; x=y=0
for i in range(70):
    E,yaw,pit=view(c.e); q=c.P[1]; d=(q['x']-E[0],1085-E[1],q['z']-E[2]); a=math.atan2(d[0],d[2]); th=math.atan2(d[1],math.hypot(d[0],d[2])); ex=-wrap(a-yaw)/.0003125/6; ey=(th-pit)/.0001875/6
    if i%4==0: print(i,'yaw %.3f want %.3f pit %.3f want %.3f'%(yaw,a,pit,th),int(x),int(y),c.e.rd(0x803AE768,8).hex(),hex(q['o']),hex(c.e.w(0x803AE758)),c.e.w(0x80382BFC))
    gx=max(-66,min(66,ex)); gy=max(-66,min(66,ey)); x+=max(-12,min(12,gx-x)); y+=max(-12,min(12,gy-y)); X,Y=int(round(x)),int(round(y)); c.step('Z',X if abs(X)>=7 else 0,Y if abs(Y)>=7 else 0,raw=True)
c.e.shot('/srv/bz/w/k3.png'); c.e.close(); print(time.time()-t)
