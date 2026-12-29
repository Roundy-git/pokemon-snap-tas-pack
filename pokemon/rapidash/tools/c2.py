from rs import *; import time
from multiprocessing import Pool
def f(j): a,use,s,lo,hi=j; L.setmind(60.); L.setbox(d_([1370,2890,0,1310])); v,x,q=anneal(a,use,lo,hi,int(sys.argv[6]) if len(sys.argv)>6 else 1700,s); return v,x,a,use,q
if __name__=='__main__':
    use=int(sys.argv[1],2); aa=[int(c) for c in sys.argv[3]]; t=time.time(); W=[(k*20,k*20+20) for k in range(0,int(sys.argv[4]))]
    J=[(a,use,s,lo,min(hi,len(PR)-1)) for lo,hi in W for a in aa for s in range(int(sys.argv[5]))]
    R=Pool(int(sys.argv[7]) if len(sys.argv)>7 else 2).map(f,J,chunksize=1); R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[2],'wb'))
    print(time.time()-t); Z={}
    for r in R: Z.setdefault((int(r[4][0])//20,r[2]),[]).append(round(r[0]))
    for k in range(20): print('p%.1f'%(k*.1),{a:Z.get((k,a),[])[:3] for a in aa})
    print(show(R[0][4],R[0][2]))
