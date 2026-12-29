from pat import *
# deep search: c=[i3s (event step of p3), a=s3-s1, b=s2-s3, i2, dk=kp-s3, p, la, yaw, pit]
T=time.time(); rng=np.random.RandomState(int(sys.argv[2])); ST=[[296,47,3,57,18,1.228,.106,.415,-.029],[296,47,3,57,19,1.231,.16,.408,-.028],[297,47,4,57,20,1.229,.09,.413,-.025],[297,47,3,57,20,1.227,.08,.418,-.025],[295,48,-14,60,8,1.204,.094,.482,-.022],[296,47,3,57,19,1.2353,.16,.398,-.033]]
def rc(c): s3,a,b,i2,dk,p,la,y,pi=c; return recx((s3-a,s3,s3+b,i2),s3+dk,p,la,y,pi)
ALL={}; P=[(0,c) for c in ST]
while T+float(sys.argv[1])>time.time():
    J=[]
    for _ in range(200):
        c=list(P[min(int(rng.exponential(5)),len(P)-1)][1]); s=10**(-rng.uniform(0,1.4))
        if rng.rand()<.6:
            j=rng.randint(5); c[j]+=int(rng.choice([-1,1])); 
            if j==0 and rng.rand()<.5: c[4]+=0
        c[0]=int(np.clip(c[0],292,302)); c[1]=int(np.clip(c[1],44,51)); c[3]=int(np.clip(c[3],55,60))
        c[5]+=.01*s*rng.randn(); c[6]=float(np.clip(c[6]+.15*s*rng.randn(),-.05,.22)); c[7]+=.025*s*rng.randn(); c[8]+=.015*s*rng.randn(); J.append(c)
    for c,o in zip(J,prun([rc(c) for c in J],n=4)):
        h=tuple(c[:5]); v=key(o)
        if v>ALL.get(h,(0,))[0]: ALL[h]=(v,c)
    P=sorted(ALL.values(),key=lambda z:-z[0])[:25]
for v,c in P[:16]: print(round(v),c[:5],'kp',c[0]+c[4],['%.4f'%x for x in c[5:]],'lat %.3f'%(.5-.5*c[6]))
pickle.dump(ALL,open(sys.argv[3],'wb'))
