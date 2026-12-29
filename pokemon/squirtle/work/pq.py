# pq.py state tag seed secs per : proxy search from nothing, then real picture score
from evq import *
if __name__=='__main__':
    st_,tag,seed,secs,per=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); w=ldb(open('st/%s.wb'%st_,'rb').read()); w.nrand=0; w.near=1e9; w.step=0; rg=random.Random(seed); t0=time.time(); k=seed*1000; O=[]
    while time.time()-t0<secs-per*.6:
        k+=1; R=[(rg.choice((0,1,2)),12,rg.randint(-70,70),rg.randint(-70,70),0x8000,0,-rg.randint(0,10)) for _ in range(rg.randint(2,6))]; v,R,T,ev=panq(w,R,150,per,k,500); z=fin(w,R,T)
        if z is None: print('fail',v); continue
        b=shot(z); O.append((b[0],R,T,(b[1],b[2]))); print(seed,'prox',round(v),'PIC',b[0],'ev',ev,'n',len(R),'T',T,'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z),flush=True)
        pickle.dump(O,open('pq_%s_%d.p'%(tag,seed),'wb'))
