from sr import *
def j(f):
    AL.useex(1); n=os.path.basename(f).split('_')[1]; o=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; k=abs(hash(f))%9999999; r=anneal(w,o[1],3,o[2],4,k,20); pickle.dump(r,open('pool2/%05d_%s_%d.p'%(9999-r[0],n,k),'wb')); return r[0],f
if __name__=='__main__':
    with mp.Pool(4) as p:
        for x in p.imap_unordered(j,sorted(glob.glob('pool/*'))[:48]): print(*x,flush=True)
