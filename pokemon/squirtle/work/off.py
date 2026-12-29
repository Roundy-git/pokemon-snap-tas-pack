# builds offs.h from recordings: hit sphere centre minus position, in the Pokemon's own frame, per animation time
from ss import *
import glob,numpy as np
GA={0x80141f80:10,0x80141060:11,0x80141660:12,0x80140ce0:13,0x80140720:14}
D=[{} for _ in range(15)]
for f in glob.glob('*.rec'):
    for k,r in pickle.load(open(f,'rb'))[0].items():
        if r[1]>=.01: continue
        for i,(id_,an,at,loc,yaw,cx,pd,it_,tg,hid,ma) in enumerate(r[2]):
            a=GA.get(ma,an) if id_==74 else an
            if a<0 or (a==9): continue
            dx,dy,dz=cx[0]-loc[0],cx[1]-loc[1],cx[2]-loc[2]; dz-=4000*(dz>2000); s,c=math.sin(yaw),math.cos(yaw)
            D[a].setdefault(round(at*20)/20,[]).append((dx*c-dz*s,dy,dx*s+dz*c))
LN=[40,32,32,52,53,48,58,64,37,105,30,29,19,29,30]; ON=[];OF=[]; mx=0
for a in range(15):
    if len(D[a])<3 or a==2: ON.append(1); y=55 if a<10 else 84.5; y=-128 if a==9 else y; OF.append([0,y,0]*2); print(a,'none'); continue
    ks=sorted(D[a]); V=np.array([np.median(np.array(D[a][k]),0) for k in ks]); sp=max(np.ptp(np.array(D[a][k]),0).max() for k in ks); n=LN[a]*2; ON.append(n); X=np.arange(n+1)/2.; Q=np.stack([np.interp(X,ks,V[:,j]) for j in range(3)],1); OF.append([float(x) for x in Q.ravel()]); print(a,len(ks),'spread %.1f'%sp,'y %.0f..%.0f xz %.0f'%(V[:,1].min(),V[:,1].max(),np.abs(V[:,[0,2]]).max()),'t',ks[0],ks[-1])
m=max(len(o) for o in OF); open('offs.h','w').write('static const int OFFN[15]={%s};\nstatic const float OFFS[15][1][%d]={%s};\n'%(','.join(map(str,ON)),m,','.join('{{%s}}'%','.join('%.2ff'%x for x in o) for o in OF)))
