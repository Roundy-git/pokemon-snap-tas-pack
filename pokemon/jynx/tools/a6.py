from a3 import *
tag,s,kA=sys.argv[1],sys.argv[2],int(sys.argv[3]); bx,by=map(int,sys.argv[4].split(',')); e=Biz(tag,secs=100); out=[]
for a in sys.argv[5:]:
    dx,dy=map(int,a.split(',')); X=bell(bx,150); Y=bell(by,150); X[76]+=dx; Y[75]+=dy; p=shoot(e,s,X,Y,kA); E,yy,pi,k=info(p); out.append(((dx,dy),p,X,Y,list(e.log))); print(dx,dy,X[72:78],[round(v,2) for v in E],round(yy,5),round(pi,5),k,flush=True)
pickle.dump([(o[0],o[1]) for o in out],open('/srv/bz/j/a6_%s.p'%tag,'wb')); pickle.dump(out,open('/srv/bz/j/a6_%s.full'%tag,'wb')); e.close()
