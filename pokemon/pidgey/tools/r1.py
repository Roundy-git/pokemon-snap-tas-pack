from pg import *
from ks import sim
P=eval(open('pol.log').readline().split('] ',1)[1]) if len(sys.argv)<3 else eval(sys.argv[2]); tag=sys.argv[1]
e=Biz('r_'+tag,secs=70); e.load('/srv/bz/w/p590.State'); e.c={}; e.log=[]
Z,_=sim(P); tr={}; R=[]; names={0x8020a9e8:'a',0x8020c838:'c',0x8020e6b8:'e'}
n=590; saveat=[1250,1380,1440]
while n<1500:
    n+=1; b=''
    for m,d in P:
        if m<=n<m+3: b='C_Right' if d>0 else 'C_Left'
    e.step(b)
    if n<900:
        for p in pokes(e,(16,)):
            k=names.get(p['obj']); 
            if k and k not in tr and p['hdr']==0x802ccfc0: tr[k]=n
    if n in saveat: e.save('/srv/bz/w/%s_%d.State'%(tag,n))
    if n%50==0 or n==1483: E=cam(e)[0]; R.append((n,round(E[2],1),round(Z[n],1),round(view(e)[0],2)))
print(tr,{k:1479-v for k,v in tr.items()}); print(R); print({p['obj']:([round(x,1) for x in p['P']],p['hdr'],p['t']) for p in pokes(e,(16,))})
pickle.dump((P,e.log,tr),open('r_%s.p'%tag,'wb')); e.shot('/srv/bz/w/r_%s.png'%tag); e.close()
