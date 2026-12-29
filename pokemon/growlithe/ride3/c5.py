from s3 import *
def one(f):
    w=wb(open('st/w_d0.wb','rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); o=[]
    for d in (0,1,2):
        for e in (0,1):
            C.c_int.in_dll(AL,'DIL').value=d; C.c_int.in_dll(AL,'EDG').value=e; a=geo2(z); o.append(a[0])
    return o,val(z,a[1],a[2])[0]
if __name__=='__main__':
    F=sorted(glob.glob('pool/*.p'))[:40]
    with mp.Pool(4) as p: R=p.map(one,F,1)
    R=[r for r in R if r[1]>5000]; G_=np.array([r[0] for r in R]); v=np.array([r[1] for r in R])[:,None]; print('bias',(G_-v).mean(0).round(),'spread',(G_-v).std(0).round(),v.max())
