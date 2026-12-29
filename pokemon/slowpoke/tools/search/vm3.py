from two import *
TR=[eye(m,l)[[0,2]] for m in np.arange(1.9,2.62,.03) for l in(0.,.5)]
E=eye(2.688,0.); d=lambda x,z:math.degrees(math.atan2(x-E[0],-(z-E[2])))
N=[];I=[]
for x in np.arange(5600,6500,75):
    for z in np.arange(-6000,-4000,75):
        if not inR(RA,x,z) or not 8<d(x,z)<17: continue
        h=ground(x,z)[0]; y=math.atan2(x-E[0],z-E[2]); p=math.atan2(h+60-E[1]-17,math.hypot(x-E[0],z-E[2])); r=mk([2.688,0,y,p,10,x,z,1.5])
        for o in(12,24): r=setf(r,o,struct.unpack('>f',r[o:o+4])[0]+17)
        N.append(r); I.append((x,z,round(d(x,z),1),round(h),round(min(math.hypot(x-a,z-b) for a,b in TR))))
R=prun(N,n=4); O=[(i,z['clr'][2],z['tot'][2]) for i,z in zip(I,R)]
print(len(O))
for lo,hi in((0,2150),(2150,2300),(2300,2450),(2450,2600),(2600,2800),(2800,3100),(3100,3600)):
    b=[o for o in O if lo<=o[0][4]<hi]
    print(lo,hi,len(b)); 
    for a in range(8,17,2):
        c=[o for o in b if a<=o[0][2]<a+2]
        if c: q=max(c,key=lambda o:(o[1]/max(1,o[2]) if o[1]>=4 else 0)); print('   dir',a,'x z dir h reach',[float(v) for v in q[0]],'clear',q[1],'of',q[2])
