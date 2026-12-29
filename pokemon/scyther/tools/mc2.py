import sys; sys.argv=['x',sys.argv[1]]
exec(open('/tmp/sy/mc.py').read().split("if __name__")[0]); W=int(a_[1]); n=0
R=[]
for Tm in (134,136,138,143,145,147):
    for p in (-.04,0,.04,.08):
        for u in (.08,.1,.12):
            n+=1
            if n%3!=W: continue
            for g in (20,21): s,H=batch(500,.003,.6,.5,.002,u=u,gm=g,p=p,Tm=Tm); R.append((round(100*np.mean(s>=4500),1),round(100*np.mean(s>=4480),1),round(100*np.mean(s>=4440),1),Tm,p,u,g))
R.sort(reverse=True); print(R[:7])
