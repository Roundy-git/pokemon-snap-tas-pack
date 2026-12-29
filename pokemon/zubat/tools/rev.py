import glob; from w2 import *; zb.L.setlim(0,len(zb.RAIL)-1); from multiprocessing import Pool
def f(a):
    fn,i,x=a; B,_=bestaim(x[3],x[2],4000); return B,fn,x[1][:4],{k:v[2] for k,v in x[2][0].items()}
if __name__=='__main__':
    J=[];seen=set()
    for fn in sorted(glob.glob('w2_[abc]*.p')):
        for i,x in enumerate(pickle.load(open(fn,'rb'))):
            k=(fn,x[2][0]['HL'][2],x[2][0]['LOW'][2],round(struct.unpack('>3f',x[3][8:20])[2]))
            if k in seen: continue
            seen.add(k); J.append((fn,i,x))
    with Pool(4) as p: R=p.map(f,J)
    R.sort(key=lambda r:-r[0][0]); 
    for r in R[:10]: print(r)
