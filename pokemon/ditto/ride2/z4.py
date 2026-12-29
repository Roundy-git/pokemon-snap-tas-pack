import sys; X=sys.argv[1]
if X=='x': from sr2x import *
else: from sr2 import *
import glob
f=sorted(glob.glob('pool4/06049*'))[0]; n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0
r=anneal(w,o[1],3,o[2],8,1,50,2); L,z=steps(w,r[1],r[2],r[3]); print(X,r[0],r[4],geo(z),P(z))
