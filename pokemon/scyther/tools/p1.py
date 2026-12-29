from look import *
import pickle,time,sys
mode=sys.argv[1]; e=Biz('p'+mode,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/k3a.State'); e.step(); L=[]
fr=0;A=0
while time.time()-t<50:
    m,l,b=cart(e); s=scy(e,0); ls=e.w(0x80040CF4); L.append((fr,ls,m,b,s and s['path']))
    if fr%60==0: print(fr,ls,round(m,4),hex(b),s and round(s['path']%1,3),flush=True) if fr%240==0 or b==0x800f5a94 else None
    if b==0x800f5a94 and (not A):
        A=1; e.save('/srv/bz/w/A0%s.State'%mode); print('A',fr,ls,m,s and s['path'],flush=True)
    if b==0x800f5a94 and m>.60: break
    B={'n':'','r':'R','c':'CR'}[mode]
    e.step(B if not(mode=='c' and fr>1) else '',0,0); fr+=1
pickle.dump(L,open('p1%s.p'%mode,'wb')); e.close()
