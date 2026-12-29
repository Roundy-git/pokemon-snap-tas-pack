from look import *
import pickle,time,sys
tag=sys.argv[1]; R0=int(sys.argv[2]); R1=int(sys.argv[3]); e=Biz('h'+tag,secs=100); t=time.time()
for s in START: e.step(*s)
fr=0; L=[]; pb=0; pm=-1; cnt=0
while time.time()-t<85:
    e.step('R' if R0<=fr<R1 else '',0,0); fr+=1
    if fr%4: continue
    m,l,b=cart(e); ls=e.w(0x80040CF4)
    if b!=pb: print('block',fr,ls,hex(b),round(m,3),flush=True); pb=b; 
    if b in(0x800f5a78,0x800f5a94): 
        s=scy(e,0); L.append((fr,ls,m,b,s and s['path']))
        if b==0x800f5a94:
            if m>=.505 and cnt==0: cnt=1; print('m.505',fr,ls,s['path']); e.save('/srv/bz/w/H%s.State'%tag); pickle.dump(list(e.log),open('/srv/bz/w/H%s.log'%tag,'wb'))
            if m>.515 and cnt==1: cnt=2; print('go',fr,ls,s['path'])
            if m>.7: break
    pm=m
print('end',fr,m,time.time()-t); pickle.dump(L,open('h1%s.p'%tag,'wb')); e.close()
