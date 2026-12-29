from p1 import *
import glob
def grid(b,ys,ps,nj=2):
    J=[(y,p) for p in ps for y in ys]; O=oracle.prun([reaim(b,*j) for j in J],n=nj); return np.array([o['score'] for o in O]).reshape(len(ps),len(ys))
if __name__=='__main__':
    for f in sys.argv[1].split(','):
        N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); ys=np.arange(1.43,1.4581,.0028); ps=np.arange(.428,.4681,.004); M=grid(r['b'],ys,ps); print(f,J[:1]+J[4:5],'k3',r['k3'],'hit',r['hit'],'best',M.max(),[(round(float(ys[j]),4),round(float(ps[i]),4)) for i,j in zip(*np.where(M>=M.max()-10))][:8]); print(M,flush=True)
