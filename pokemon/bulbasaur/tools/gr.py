from crc import *
import multiprocessing as mp
C.setcfg(100,100,0x3ff,0x3ff,0,176)
def g(a):
    m,f,ql,ll=a; y=f['c']['eye'][1]; s,b=cam(mm(f,AI),ql-.002,ql+.002,ll-.02 if ll else 0,ll+.02,y-.3,y+.3,250,700); return s,m,f['T'],ql,ll,b
if __name__=='__main__':
    J=[]
    for m in sys.argv[1:]:
        t,v,b,T0,*_=pickle.load(open('fl_%s.p'%m,'rb')); TP=T0+int(b[2]); L=pickle.load(open('log_p%ss.p'%m,'rb')); D={f['T']:f for f in L}
        for T in range(TP-2,TP+7,2):
            f=D.get(T) or D.get(T+1)
            if f:
                for ql,ll in((1.366,.1),(1.375,.1),(1.375,.2),(1.383,.2),(1.383,.3)): J.append((m,f,ql,ll))
    with mp.Pool(4) as p: r=p.map(g,J,1)
    for k in range(0,len(r),5): print(r[k][1],r[k][2],[round(a[0]) for a in r[k:k+5]])
    r.sort(key=lambda a:-a[0]); print(r[0][1:5]); show(r[0][0],r[0][5])
import multiprocessing as mp
if __name__!='__main__': pass
