from a3 import *
tag,s,kA=sys.argv[1],sys.argv[2],int(sys.argv[3]); e=Biz(tag,secs=100); out=[]
for a in sys.argv[4:]:
    x,y=map(int,a.split(',')); p=shoot(e,s,bell(x,150),bell(y,150),kA); E,yy,pi,k=info(p); out.append(((x,y),p)); print(x,y,[round(v,2) for v in E],round(yy,5),round(pi,5),k,flush=True)
pickle.dump(out,open('/srv/bz/j/a5_%s.p'%tag,'wb')); e.close()
