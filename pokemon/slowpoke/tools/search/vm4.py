from two import *
N=[];I=[]
ys,xs=np.nonzero(RA); pts=[(x*20.,y*20.-10500) for x,y in zip(xs[::1],ys[::1])]
pts=[p for p in pts if p[0]%80==0 and p[1]%80==20 or (p[0]%80==0 and p[1]%80==60)]
for m in (2.70,2.74,2.78):
    E=eye(m,0.); aM=math.atan2(E2[0]-E[0],E2[1]-E[2])
    for x,z in pts:
        a=math.atan2(x-E[0],z-E[2]); g=abs(wrap(a-aM)) if 0 else abs((a-aM+math.pi)%(2*math.pi)-math.pi); D=math.hypot(x-E[0],z-E[2])
        if g>math.radians(34) or D>5000: continue
        h=ground(x,z)[0]; p=math.atan2(h+60-E[1]-15,D); r=mk([m,0,a,p,10,x,z,1.5])
        # move the fishing one away so it can't block
        for o in(12,24): r=setf(r,o,struct.unpack('>f',r[o:o+4])[0]+18)
        N.append(r); I.append((m,x,z,round(math.degrees(g),1),round(D),round(h)))
print(len(N)); 
if len(N)>2600: k=np.linspace(0,len(N)-1,2600).astype(int); N=[N[i] for i in k]; I=[I[i] for i in k]
R=prun(N,n=4)
for m in(2.70,2.74,2.78):
    O=[(i,z['clr'][2],z['tot'][2]) for i,z in zip(I,R) if i[0]==m]; V=[o for o in O if o[1]>=1]
    print(m,'spots',len(O),'visible',len(V),'smallest angle to the fishing one',sorted(((o[0][3],o) for o in V),key=lambda t:t[0])[:5])
