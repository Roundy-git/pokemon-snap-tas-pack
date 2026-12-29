from B import *
# q per step on a straight dash from T1 base at lat 1 with L off, every step, high precision
g=G('w0',60); g.load('B1_106_175'); g.ev=dict(pickle.load(open('st/B1_106_175.p','rb'))[2]); R=[]; i=0
while i<285: R.append((g.T,)+g.q()); g.step('' if i<102 else 'R'); i+=1
pickle.dump(R,open('eq.p','wb')); g.e.close()
print([(r[0],round(r[1],5)) for r in R[98:112]],[(r[0],round(r[1],5)) for r in R[156:168]],[(r[0],round(r[1],5)) for r in R[270:285]])
