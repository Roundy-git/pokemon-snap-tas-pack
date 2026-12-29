from sr import *; import glob
AL.tail0=0
for f in glob.glob('pool/*.p'):
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; _,z=steps(w,r[1],r[2],r[3]); c=geo(z)[0]+300*z.nrand
    if abs(c+r[0]+6*len(r[1]))>90: print('drop',f,c,r[0]); os.remove(f)
