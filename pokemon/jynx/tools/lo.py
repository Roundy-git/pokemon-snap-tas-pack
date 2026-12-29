import sys; sys.path[:0]=['/tmp/w','/srv/bz/j']
from hm import *; import glob
A=pickle.load(open('/tmp/w/rail.p','rb')); PZ=np.array([a[0] for a in A]); ZZ=np.array([a[1][2] for a in A]); YY=np.array([a[1][1] for a in A])
def parse_ph(f):
    r=open(f,'rb').read(); E=struct.unpack('>3f',r[8:20]); t=[struct.unpack('>f',r[0x24+24*i:0x28+24*i])[0] for i in(0,1)]; x0=struct.unpack('>f',r[0x28:0x2c])[0]
    assert abs(x0-159.2)<1; p=float(np.interp(E[2],ZZ,PZ)); return r,E,t,p,E[1]-float(np.interp(p,PZ,YY))
def reaim(p,y,pi):
    E=struct.unpack('>3f',p[8:20]); return setf(p,20,E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y))
def sm(z):
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    s=[1000*f(c)*min(1,c/t) if t>0 else 0 for c,t in zip(z['clr'][:2],z['tot'][:2])]; return 2400+2*s[0]+s[1] if z['score']>3500 else z['score']
def cands(f,ns=14,it=350,seed0=0):
    r,E,t,p,b=parse_ph(f); o=[]
    for s in range(ns): v,yp=land(p,b,int(round(t[0])),int(round(t[1])),it,(-3.08+.0*s,-.475-.0008*(b-14)),seed0+s); o.append((v,yp.copy()))
    return r,t,p,b,sorted(o,key=lambda x:-x[0])
if __name__=='__main__':
    k,n=int(sys.argv[2]),int(sys.argv[3]); F=sorted(glob.glob(sys.argv[1]))[k::n]; J=[];I=[]; rng=np.random.default_rng(k); out={}
    for f in F:
        r,t,p,b,o=cands(f); out[f]=dict(t=t,p=p,b=b,m=o[0][0],R=[]); 
        for v,yp in o[:5]:
            for q in range(16): y=yp+(rng.normal(size=2)*[.0012,.0008] if q else 0); J.append(reaim(r,*y)); I.append((f,y))
    R=prun(J,n=1)
    for (f,y),z in zip(I,R): out[f]['R'].append((z['score'],sm(z),y,z['clr'][:2],z['tot'][:2]))
    for f in F: d=out[f]; b=max(d['R'],key=lambda x:x[:2]); print(f.split('/')[-1][2:-3],[round(x,1) for x in d['t']],round(d['p'],5),round(d['b'],1),'model',round(d['m']),'real',b[0],round(b[1]),b[2].round(4).tolist(),'max sm',round(max(x[1] for x in d['R'])),'n>=4460',sum(x[0]>=4460 for x in d['R']))
    pickle.dump(out,open('/srv/bz/j/lo_%d.p'%k,'wb'))
