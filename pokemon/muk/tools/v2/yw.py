from hv0 import *
A=A[:5]; J=[];K=[]
P=[(857,1409),(837,1470),(800,1440)]; sel=int(sys.argv[1]); 
if sel==1: I_=2; POS=P; Y=np.arange(0,6.28,.524); FR=[(0,0),(0,14),(1,0),(1,8),(1,16),(1,24)]
else: I_=1; POS=[(815,-395),(726,-441),(869,-250)]; Y=np.arange(0,6.28,.524); FR=[(0,0),(0,14),(1,0),(1,8),(1,16),(1,24)]
for x,z in POS:
    for y in Y:
        for a,t in FR:
            r=setpk(an(rec,I_,a,float(t)),I_,x=x-500.,z=z-4000.,yaw=float(y))
            for j,(yy,q) in enumerate(A): J.append(reaim(r,yy,q)); K.append(((x,z),round(float(y),1),(a,t)))
T0=time.time(); R=prun(J,n=3); B={}
for k,z in zip(K,R): B[k]=max(B.get(k,(0,)),(z['score'],[(c,u) for c,u in zip(z['clr'],z['tot']) if u>0]))
print(len(J),'%.0fs'%(time.time()-T0))
for ps in POS:
    print(ps); 
    for f in FR: print('  ',f,[B[(ps,round(float(y),1),f)][0] for y in Y])
top=sorted(B.items(),key=lambda kv:-kv[1][0])[:6]; [print(t) for t in top]
