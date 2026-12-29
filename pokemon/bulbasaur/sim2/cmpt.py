# cmpt.py plan tag : planned end against the saved real end
from sr import *; import ex
n,r,L=pickle.load(open('st/plan_%s.p'%sys.argv[1],'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; print(len(L))
for u in L: wstep(w,*u)
print(dsc(w)); print(dsc(wb(open('st/w_%s.wb'%sys.argv[1],'rb').read()))); print(ex.exact(w)[0])
