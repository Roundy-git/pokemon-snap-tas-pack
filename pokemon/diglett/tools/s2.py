from q4 import *
X=int(sys.argv[1]); mode=sys.argv[2]; pre,v2,R=pickle.load(open('/srv/bz/nA20_%d.pk'%X,'rb')); s2='/srv/bz/w/nA20_%d.State'%X; e=Gm('s2%d%s'%(X,mode),secs=70); b,x0,y0=dec(v2); print('stick',x0,y0,R[-1][0])
k=R[-1][0]; V={'a':[('c%d'%x,[(x-x0,-y0)]*22) for x in (-9,-8,-7,-6,-5,0)],'b':[('m%d_%d'%(x,n),[(x-x0,-y0)]*n+[(-7-x0,-y0)]*(22-n)) for x,n in((-8,2),(-8,3),(-8,4),(-9,2),(0,2),(0,1))],'c':[('y%d_%d'%(y,n),[(0,y-y0)]*n+[(0,-y0)]*(22-n)) for y,n in((7,2),(8,2),(9,2),(8,3),(8,4),(7,1))]}[mode]
for name,c in V:
    p=shoot(e,s2,v2,k,c); E,y,pt=info(p); print(X,name,d2(p)[2],round(E[0],2),round(y,5),round(pt,5),flush=True)
e.close()
