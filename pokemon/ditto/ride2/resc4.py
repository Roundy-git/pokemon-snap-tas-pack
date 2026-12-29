from sr2 import *; import glob
def one(f):
    q=os.path.basename(f)[:-2].split('_')
    if int(q[0])<4500: return
    n='_'.join(q[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,o[1],o[2],o[3]); v=6300-geo(z)[0]-6*len(o[1])-70*z.nrand
    os.rename(f,'pool4g/'+os.path.basename(f))
    if v>4500: pickle.dump((v-6300,)+tuple(o[1:]),open('pool4/%05d_%s_%s.p'%(v,n,q[3]),'wb'))
with mp.Pool(4) as p: p.map(one,glob.glob('pool4/*.p'))
