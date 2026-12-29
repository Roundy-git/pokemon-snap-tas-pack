src=open('y2.py').read(); i=src.index("Q=[["); exec(src[:i])
import re
L=[l for l in open('tree3.txt') if 'SOL' in l]; 
want=['U7668','U7772','U7619'][k]; l=[x for x in L if want in x][0]; q=eval(l.split('| ')[-1]); print(k,want,flush=True)
e.load('/srv/bz/w/n4.State'); n0=len(e.log); stepto([x for x in q if x[0]<6712],6712)
for x in [x for x in q if x[0]>=6712]: stepto([x],x[0]+59)
T=e.w(0x80040CF4); print(k,T,inv(BASE,e.w(0x80040F40),3600),flush=True); e.save('/srv/bz/w/y3a_%d.State'%k); pickle.dump(e.log[n0:],open('y3a_%d.p'%k,'wb'))
C,F,_=trace(e,[(T+4,'C_Right'),(T+120,'C_Left')],7345); print(k,[c[:2] for c in C],flush=True); e.save('/srv/bz/w/y3b_%d.State'%k); pickle.dump(e.log[n0:],open('y3b_%d.p'%k,'wb'))
C,F,_=trace(e,[],[7480,7500,7400][k]); print(k,[c[:2] for c in C],F); S=st(e); print(k,S['T'],S['p'],S['eye'],view(S)); e.close()
