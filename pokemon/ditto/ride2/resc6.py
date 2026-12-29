import sys; sys.argv=['x']
from z5 import *
AL.gout.restype=fl
def one(f):
    n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,*o[1:4]); g=geo(z)[0]; b=val(z,C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True) if g<900 else (0,0,0)
    q=6300-g-6*len(o[1])-40*z.nrand; r=0
    if q>4800: pickle.dump((q-6300,)+tuple(o[1:4]),open('p4n/%05d_%s_%s'%(q,n,f.split('_')[-1]),'wb'))
    if b[0]>5800: pickle.dump((0,)+tuple(o[1:4])+(b,z.nrand),open('p6n/%05d_%s_%s'%(b[0],n,f.split('_')[-1]),'wb'))
    return f,b[0]
if __name__=='__main__':
    os.makedirs('p4n',exist_ok=True); os.makedirs('p6n',exist_ok=True); F=[f for f in glob.glob('pool4/*_sp*.p')+glob.glob('pool6/*_sp*.p') if not os.path.basename(f).startswith('-')]
    with mp.Pool(4) as p: R=p.map(one,F,4)
    B={}
    for f,b in R:
        k=(f.split('/')[0],'_'.join(f.split('_')[1:3])); a=int(os.path.basename(f).split('_')[0]); B.setdefault(k,[0,0]); B[k]=[max(B[k][0],a),max(B[k][1],round(b))]
    for k,v in sorted(B.items(),key=lambda x:-x[1][0]): 
        if k[0]=='pool6': print(k[1],'before',v[0],'now',v[1])
