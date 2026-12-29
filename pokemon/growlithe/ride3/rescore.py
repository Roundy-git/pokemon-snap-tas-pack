from s3 import *; import glob
def one(f):
    b=os.path.basename(f); n=b.split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); q=anneal(w,r[1],3,r[2],.2,1,5); L,z=steps(w,*q[1:4]); a=geo2(z); q_=val(z,a[1],a[2])[0]; return f,q,'%05d_%s_%s'%(max(0,6600-q_),n,b.split('_')[2])
if __name__=='__main__':
    os.makedirs('poolo',exist_ok=True)
    F=sorted(glob.glob('pool/*.p'))[:140]
    with mp.Pool(4) as p: R=p.map(one,F,4)
    for f in glob.glob('pool/*.p'): os.rename(f,'poolo/'+os.path.basename(f))
    for f,q,n in R: pickle.dump(q,open('pool/'+n,'wb'))
    print(len(R),[6600-int(os.path.basename(f)[:5]) for f in sorted(glob.glob('pool/*.p'))[:12]])
