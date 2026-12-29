import sys; WW=float(sys.argv[1]); sys.argv=['x','1']
exec(open('/tmp/sy/mc.py').read().split("if __name__")[0])
def apple(D,Ta,p0,ey,ep):
    e=bs.eyeT(Ta+(p0-.027)/.00478); pv=(bs.eyeT(Ta)-bs.eyeT(Ta-3))/3; hv=D[1]; t=np.array([D[0],hv+bs.CO+48.7,D[2]])
    n=20.
    for _ in range(12):
        d=t-e-pv*.5*n; h=math.hypot(d[0],d[2]); a=math.atan2(d[1]+.15*n*(n+1),h); n=h/(25*math.cos(a))
    yw=math.atan2(d[0],d[2])+ey; a+=ep; q=e.copy(); v=50*np.array([math.cos(a)*math.sin(yw),math.sin(a),math.cos(a)*math.cos(yw)])+pv; H=[]
    for T in range(1,75):
        dp=sum(4.95*(m if m<=7 else 14-m) for m in [T-1-h for h in H] if 0<m<14); c=np.array([D[0],hv-dp+bs.CO,D[2]]); w=v*.5; sp=np.linalg.norm(w); vh=w/sp; d=c-q; f=vh@d; D2=d@d; R2=bs.R**2
        if f>0 and D2-f*f<=R2 and f-math.sqrt(R2-D2+f*f)<sp:
            g=f-math.sqrt(R2-D2+f*f); H.append(T); P=q+g*vh; nn=(P-c)/np.linalg.norm(P-c); r=vh-2*(vh@nn)*nn; nv=r*sp*.5; nv[1]-=.6
            if np.linalg.norm(nv)<10: nv=nn*10
            v=nv; q=P+nv*.5; continue
        v=v-[0,.6,0]; q=q+v*.5
        if q[1]<300: break
    return [Ta+h for h in H]
def run(N,sa,st,sg,wait,Tm=145,gm=21,useapple=True):
    Q=[];DD=[];b2=0
    for _ in range(N):
        p0=.027+rng.normal(0,.008); Tb=int(round(Tm+rng.normal(0,st))); q,D,h,dep,k=shot(p0,Tb,int(round(gm+rng.normal(0,sg))),.1+rng.normal(0,sa),rng.normal(0,sa),int(rng.uniform(0,2)))
        if useapple:
            base=D+[0,dep,0]; H=apple(base,Tb-int(round(wait+abs(rng.normal(0,2)))),p0,rng.normal(0,sa),rng.normal(0,sa)); b2+=len(H)>1
            T=k+129; D=D-[0,sum(4.95*(m if m<=7 else 14-m) for m in [T-h_ for h_ in H] if 0<m<14),0]
        q[5]=int(min(171,max(0,q[5]))); Q.append(q);DD.append(D)
    s,_=score(evn(np.array(Q),np.array(DD))); print('aim %.1f deg'%math.degrees(sa),'apple' if useapple else 'ball only','wait',wait,'2 bounces %.0f%%'%(100*b2/N),' '.join('%d+:%.1f%%'%(c,100*np.mean(s>=c)) for c in (4440,4480,4500,4520,4540)),'max',s.max(),flush=True)
for A in (True,False): run(4000,math.radians(WW),2,1.5,46,useapple=A)
