from sg2 import *
# tag start t yaw pit twp wwp yphoto end saves...
a=sys.argv; tag,start=a[1],a[2]; t,y,p,tw,ww,yp,pp,end=int(a[3]),*map(float,a[4:6]),int(a[6]),*map(float,a[7:10]),int(a[10]); sv=[int(v) for v in a[11:]]
c=Run(tag,start); e=c.e; n0=len(c.log); M3=[]
while len(c.log)-n0<t: c.trk(y,p)
print('aim at throw',[round(v,3) for v in cross(e)[:2]]); c.step('A',c.x,c.y)
while len(c.log)-n0<end:
    n=len(c.log)-n0; c.trk(ww if n<tw else yp,pp,mx=60,dead=.012); n+=1
    s=st(e); r=raw(e); d=[math.dist((s['eye'][0],s['eye'][1]-100,s['eye'][2]),getpos(e,r[i])) for i in(1,3)]; M3.append((n,round(d[0],1),round(d[1],1)))
    if n in sv:
        it=[q['pos'] for q in items(e)][-1]; pickle.dump(scene(e,0,(it[0],it[2])),open(W+'%s_%d.sc'%(tag,n),'wb')); c.keep('%s_%d'%(tag,n))
    if n%20==0 or n>end-8: print(n,round(s['p'],4),round(s['c'],3),round(s['yaw'],2),[round(v,2) for v in cross(e)[:2]],M3[-1][1:],[row(e,m) for m in r.values()])
print(min((m for m in M3 if m[0]>100),key=lambda m:m[1]),min((m for m in M3 if m[0]>100 and m[0]<222),key=lambda m:m[2])); e.shot(S+tag+'.png'); e.close()
