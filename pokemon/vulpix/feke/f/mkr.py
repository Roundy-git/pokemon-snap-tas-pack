from live import *
g=G('mkr',300)
for k in (3,4,5):
    g.load('L2_s%d'%k); b=sync(open('/tmp/L2_s%d.wb'%k,'rb').read(),g); open('w_Q%d.wb'%k,'wb').write(b); v=pickle.load(open('/tmp/L2_s%d.p'%k,'rb')); n=0
    for f in glob.glob('pool/R%dF_05[67]*'%k):
        o=pickle.load(open(f,'rb')); 
        w=wb(b); B=judge(w,(0,[tuple(x) for x in o[1]],o[2]),(-2,0,2)); n+=1; pickle.dump((B[0],o[1],B[1] if B[0] else o[2],0),open('pool/Q%dF_%05d_0_%d.p'%(k,B[0],n),'wb'))
L4=pickle.load(open('/tmp/L4_s5.p','rb'))
g.e.close()
