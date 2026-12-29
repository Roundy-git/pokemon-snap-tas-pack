# fek.py world seed secs tag : search rides that end in Feke's setup (eating + knocked over); the bonus for the setup fades out
from rl2 import *
F_=C.c_float.in_dll(AL,'FEK'); C.c_float.in_dll(AL,'QMIN').value=0; K_=C.c_float.in_dll(AL,'FARK'); P1,P2,P3,NS=eval(os.environ.get('PH','(1.5,8,8,8)'))
if __name__=='__main__':
    wf,seed,secs,tag=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; w=ldw(wf); w.nrand=0; rg=random.Random(seed); t0=time.time(); k=seed*100000; best=0; NF=0; AN=eval(os.environ.get('NN','(1,4)'))
    while time.time()-t0<secs-28:
        L=[]; F_.value=400; K_.value=4
        for _ in range(NS): k+=1; on(False); L.append(anneal(w,rg.randint(*AN),None,P1,k,300))
        L.sort(key=lambda r:-r[0]); r=L[0]; F_.value=300; K_.value=2; on(False); k+=1; r=anneal(w,len(r[1]),r[1],P2,k,150); F_.value=150; K_.value=1; on(True); k+=1; r=anneal(w,len(r[1]),r[1],P3/2,k,80); F_.value=0; K_.value=0; k+=1; r=anneal(w,len(r[1]),r[1],P3/2,k,30); on(False); B=judge(w,r,(0,))
        if B[0]: NF+=1; pickle.dump((B[0],r[1],B[1],r[0]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(tag,B[0],seed,NF),'wb'))
        if B[0]>5000: print(wf[2:-3],B[0],'n',len(r[1]),'bt',B[1],B[3],sd(B[2][3]),flush=True)
