from two import *
from PIL import Image,ImageDraw
def vmap(m,l,xs,zs,n=4,ry=1.):
    E=eye(m,l); N=[];I=[]
    for x in xs:
        for z in zs:
            if not inR(RA,x,z): continue
            h=ground(x,z)[0]; y=math.atan2(x-E[0],z-E[2]); p=math.atan2(h+60-E[1],math.hypot(x-E[0],z-E[2])); N.append(mk([m,l,y,p,20,x,z,ry])); I.append((x,z))
    return {i:(z['clr'][2],z['px'][2]) for i,z in zip(I,prun(N,n=n))},E
if __name__=='__main__':
    xs=np.arange(3600,6800,60);zs=np.arange(-5400,-3300,60)
    for m,l in ((2.685,0.),(2.75,0.)):
        r,E=vmap(m,l,xs,zs); pickle.dump(r,open('/tmp/w/vm_%.3f.p'%m,'wb')); d=lambda x,z:math.degrees(math.atan2(x-E[0],-(z-E[2])))
        print(m,l,E.round(),'dir M',round(d(5497,-2010),1),'dir E2',round(d(*E2),1)); V=[(k,c,p) for k,(c,p) in r.items() if p and c>=4 and c/p>.6]; print(len(r),len(V))
        for k,c,p in sorted(V,key=lambda t:-d(*t[0]))[:14]: print('  ',[int(v) for v in k],c,p,'dir',round(d(*k),1),'dist',round(math.hypot(k[0]-E[0],k[1]-E[2])))
