from sr import *; import glob
for f in glob.glob('pool/*.p'):
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=anneal(w,r[1],3,r[2],.05,1,1); os.remove(f); pickle.dump(r,open('pool/%05d_%s_%s'%(-r[0],n,f.split('_')[2]),'wb'))
