from sg2 import *
nm,na,seed,secs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); o=dict(OP,fc=False); 
for a in sys.argv[5:]: k,v=a.split('='); o[k]=float(v)
o9.c_double.in_dll(o9.SS,'MARG').value=o.pop('MG',250.5)
sc=pickle.load(open(W+nm+'.sc','rb')); SC=Sc(*sc)
qf='p9_%s_%d_'%(nm,na); import glob; q0=None
if seed>=10: P=sum([pickle.load(open(f,'rb')) for f in glob.glob(qf+'*.p')],[]); P.sort(key=lambda r:-r[0]); q0=[p[1] for p in P[:8]]
B=anneal(SC,na,seed,secs,o,q0=q0,s0=.15 if q0 is None else [.02,.05,.1][seed%3],it=9000 if q0 is None else 5000); pickle.dump(B[:10],open(qf+'%d.p'%seed,'wb')); print('##',nm,na,seed,len(B),[int(b[0]) for b in B[:8]])
for v,q in B[:2]: show(SC,q,na,o)
