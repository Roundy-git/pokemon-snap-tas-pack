from auto import *
# reference ride from the kick: keep looking at the ledge
P=Au('t1','/srv/bz/w/kick.State',secs=100); e=P.e; R=[]; t0=time.time()
P.on=None; 
while gpp(P)<4.93 and time.time()-t0<85:
    E,y,p=aim(e); t=math.atan2(-7650-E[0],850-E[2]); d=math.atan2(150-E[1],math.hypot(-7650-E[0],850-E[2])); dy=wr(t-y); x=max(-50,min(50,-dy*300)) if abs(dy)>.03 else 0; v=max(-50,min(50,(d-p)*300)) if abs(d-p)>.03 else 0
    P.step('',int(x),int(v)); c=cart(e); R.append((c['T'],c['blk']+c['p'],c['lat'],*c['eye'],y))
R=np.array(R); np.save('rail1.npy',R)
for r in R[::60]: print([round(v,3) for v in r])
e.close()
