from s2 import *
PR=[(f,-16,0) for f in range(Zf-3,Zf)]
T={'base':pulse([]),'pre':pulse(PR)}
for f in range(Zf+14,A+3): T[f'f{f}']=pulse(PR+[(f,40,40)])
ph,lg=tr.run('/srv/bz/w/m2.State',S,T,'s3',t=170,movie='/srv/bz/w/m2.bk2')
b0=tr.view(E(ph['base'])); W={}
for k in T:
    if k in ph: v=tr.view(E(ph[k])); a,c=(v[0]-b0[0])/-.0003125,(v[1]-b0[1])/.0001875; W[k]=(a,c); print(k,'%.3f %.3f'%(a,c),end=' | ')
pickle.dump(W,open('/tmp/bk/s3.p','wb'))
