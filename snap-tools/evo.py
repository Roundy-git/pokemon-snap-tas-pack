from s1 import *; import random,glob
random.seed(int(sys.argv[1])); T0=time.time(); O=sorted(sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/foc_*.p')),[]),reverse=True)
P=[(o[1]/o[2]*(200+1.05*o[1]),o[1],o[2],o[5][1:]) for o in O[:60]]; n=0
for g in range(6):
    s=(1,.6,.4,.25,.15,.1)[g]; ph=[];K=[]
    for i in range(1500):
        _,_,_,(x,t,px,py)=random.choice(P[:60]); x+=random.gauss(0,1.5*s); t=max(0,t+random.gauss(0,1*s)); px+=random.gauss(0,.3*s)+random.choice([0,0,0,1,-1]); py+=random.gauss(0,.3*s); px=min(26,max(8,px)); py=min(9,max(3.5,py)) 
        E=eye_at(x); at,_=aim_px(E,M2C,px,py); q=setpk(setf(hid,8,*E,*at),1,t=t)
        for z in range(2,12): q=q[:0x20+24*z]+bytes(24)+q[0x38+24*z:]
        ph.append(q); K.append((x,t,px,py))
    for k,a in zip(K,prun(ph)):
        c,T=a['clr'][1],a['tot'][1]
        if c>=4 and T: P.append((c/T*(200+1.05*c),c,T,k))
    P=sorted(P,reverse=True)[:120]; n+=1500; print(n,'%.0fs'%(time.time()-T0),[(round(p[0]),p[1],p[2]) for p in P[:6]],flush=True)
    if time.time()-T0>170: break
pickle.dump(P,open('/tmp/w/evo.p','wb')); print(*P[:5],sep='\n')
