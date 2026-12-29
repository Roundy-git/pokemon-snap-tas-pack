import sys; sys.path.insert(0,'/tmp/w')
from sc import *
F=int(sys.argv[1]); X=eval(sys.argv[2]); Ys=eval(sys.argv[3])
P=[r for r in pickle.load(open('/tmp/w/g5_f.p','rb')) if r[1]==F][0][2]; e=struct.unpack('>3f',P[8:20]); Y0,T0=2.813908928385561,-0.0010242463949064868
J=[(x,y) for x in X for y in Ys]
def ab(x,y): Y=Y0-.0003125*x; T=T0+.0001875*y; return setf(P,0x14,e[0]+20*math.cos(T)*math.sin(Y),e[1]+20*math.sin(T),e[2]+20*math.cos(T)*math.cos(Y))
q=prun([ab(*j) for j in J]); pickle.dump({j:(s['score'],s['same']) for j,s in zip(J,q)},open('/tmp/w/lat_%d_%d_%d.p'%(F,X[0],Ys[0]),'wb'))
for x in X: print(F,x,' '.join('%3d%s'%(s['score']-4600 if s['score']>4600 else 0,'') for j,s in zip(J,q) if j[0]==x))
print('ys',list(Ys))
