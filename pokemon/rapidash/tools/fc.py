from fz import *
import fz
fz.NN=280; fz.RR=1
def j2(a):
    cfg,s=a; b=(-1,)
    for k in (446,450,454,458,462):
        for p in (1.76,1.768,1.776):
            for la in (-1,-.9):
                o=job((cfg,k,p,la,s))
                b=max(b,max(o),key=lambda v:v[0])
    return b,cfg
if __name__=='__main__':
    C=eval(sys.argv[1]); T=time.time()
    sys.modules['__main__'].__dict__.update()
    with Pool(4) as P: R=P.map(j2,[(c,i) for i,c in enumerate(C)],chunksize=1)
    R.sort(key=lambda r:-r[0][0]); O=prun([torec(r[0][1]) for r in R],n=3)
    for r,o in zip(R,O): print(r[1],round(r[0][0]),'real',o['score'],r[0][1][5],['%.3f'%v for v in r[0][1][6:10]],o['same'],o['clr'][:4],o['tot'][:4])
    print('%.0f s'%(time.time()-T))
