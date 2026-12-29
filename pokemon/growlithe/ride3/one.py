from syn import *
n,f=sys.argv[1:3]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); a=geo2(z); v=val(z,a[1],a[2],True); e=tuple(z.c.eye); Q=prun([rec(z,e,at_of(e,v[1]+.008*i,v[2]+.012*j)) for i in range(-3,4) for j in range(-3,4)]); print(n,'nrand',z.nrand,'sim',v,'game scorer',max(q['score'] for q in Q),dsc(z))
