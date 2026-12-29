from a3 import *
tag=sys.argv[1]; c,K,Ta,d=7223,6870,6590,160; e=Biz(tag,secs=114); 
for tz in map(int,sys.argv[2:]):
    s='/srv/bz/w/zt%d.State'%tz; pre=base(e,Ta,d,c,K,s,TZ=tz); pickle.dump(pre,open(s+'.p','wb')); k0=e.w(0x80040CF4)
    X=bell(-215,150);Y=bell(-2758,150); X[76]+=1; p=shoot(e,s,X,Y,194-(tz-7290)); E,yy,pi,k=info(p); print(tz,k0,[round(v,2) for v in E],round(yy,5),round(pi,5),k,'yaw units off',round((yy+3.0756)/.0003125,2),'pit',round((pi+.49645)/.0001875,2),flush=True)
e.close()
