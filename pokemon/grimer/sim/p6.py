import p5; from p5 import *
_B=pickle.load(open('/tmp/m/ftab.p','rb')); _R=4440
def _t(i,df): 
    d={k[1:]:v[0]-_R for k,v in _B.items() if k[0]==i}; f0={k:max(v,-400) for k,v in d.items()}
    fn='/tmp/m/_t%d.p'%i; pickle.dump(f0,open(fn,'wb')); return tab2(fn,0,df)
def _sm(d):
    X=sorted({k[0] for k in d}); Z=sorted({k[1] for k in d}); o={}
    for (x,z) in d:
        i,j=X.index(x),Z.index(z); a=[(d[(X[u],Z[v])],(2 if u==i else 1)*(2 if v==j else 1)) for u in range(max(0,i-1),min(len(X),i+2)) for v in range(max(0,j-1),min(len(Z),j+2)) if (X[u],Z[v]) in d]; o[(x,z)]=sum(p*q for p,q in a)/sum(q for _,q in a)
    return o
def _t(i,df,d=None):
    d=d or {k[1:]:v[1]-4400 for k,v in _B.items() if k[0]==i}; fn='/tmp/m/_t%d_%d.p'%(i,os.getpid()); pickle.dump(_sm({k:max(v,-400) for k,v in d.items()}),open(fn,'wb')); r=tab2(fn,0,df); os.remove(fn); return r
_f1,_f2,_f3=_t(1,0),_t(2,0),_t(3,0,{k[1:]:max(v)[1]-4400 for k,v in pickle.load(open('/tmp/m/ftab2.p','rb')).items()})
CAM=(-532,3745)
def F1(x,z): return _f1(x,z)
def F2(x,z): return _f2(x,z)
def F3(x,z,y):
    cd=math.atan2(CAM[0]-x,CAM[1]-z); e=abs((y-cd+math.pi)%(2*math.pi)-math.pi); return _f3(x,z)*float(os.environ.get('K3','1'))-(0 if e<.2 else min(500,(e-.2)*1500))
p5.F1,p5.F2,p5.F3=F1,F2,F3; 
GO={1:(930,-220,260),2:(800,1380,75),3:(-200,2900,50,-.3,.55)}
def tot(c): return F1(*c.pose(1)[:2])+F2(*c.pose(2)[:2])
def F3p(x,z): return _f3(x,z)
