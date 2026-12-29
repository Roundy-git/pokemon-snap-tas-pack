# nx.py planfile newstart k firstw [dropturn] : rest of a plan from action k on, for a start made during the ride -> pool6
from z5 import *
f,n,k,w0=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); o=pickle.load(open(f,'rb')); a=[list(x) for x in o[1][k:]]; a[0][6]=w0
if len(sys.argv)>5: a[0][0]=0
a=[tuple(x) for x in a]; w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,a,o[2],o[3]); g=geo(z); b=val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True); print(n,dsc(z),'geo',g,'pic',b,'rand',z.nrand)
pickle.dump((0,a,o[2],o[3],b,z.nrand),open('pool6/%05d_%s_1.p'%(b[0],n),'wb'))
