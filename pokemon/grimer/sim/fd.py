import sys; TG=['t5']
exec(open('/tmp/m/ra.py').read().split("def job(k)")[0].replace("A=sys.argv[:]","A=['x','t5']"))
import random,time
t0=time.time(); out={}
for s,nm,nt,Ts in (('t5','z1_2',2,(108,)),('t8','z2_3',4,(109,)),('t9','z1_3',3,(102,)),('t7','z1_1',1,(101,))):
    P=pickle.load(open(s+'.ph','rb')); B=pickle.load(open(s+'.ra','rb'))
    k=[k for k in P if k[0]==nm and k[1]==nt and k[3]==Ts[0]]; k=max(k,key=lambda k:B[k][0]); o=[(z[0],tuple(map(float,z[1]))) for z in pickle.load(open('rb_%s_%s_%s.p'%(s,nt,k[3]),'rb'))]
    for r in range(3):
        top=sorted(o,reverse=True)[:25]; C=[(y+random.gauss(0,.012/(r+1)),p+random.gauss(0,.006/(r+1))) for y,p in (random.choice(top)[1] for _ in range(420))]; o+=[(z['score'],a) for z,a in zip(ver.oracle.prun([re(P[k],*a) for a in C]),C)]
    o.sort(reverse=True); g=[a for a in o if a[0]>=4340]; out[(s,nt)]=(k,P[k],o)
    print(s,nt,k,'best',o[0],'n4340 %d of %d'%(len(g),len(o)),'%.0fs'%(time.time()-t0)); print('   ',[(a[0],round(a[1][0],4),round(a[1][1],4)) for a in o[:12]])
pickle.dump(out,open('fd.p','wb'))
