# s3.py seed : from c0: ball at G3 (jump .2708/.2711), apple for S3 (jump .28213), ball at G2 (jump .29315)
from ride import *
w=ldb(open('st/c0.wb','rb').read()); sd=int(sys.argv[1]); te=time.time()+52; n=0; O=[]
while time.time()<te:
    n+=1; z=cpw(w); yb(.9,-1); cm(.2628,.2652); L,i=snapb(z,2,.27081,70,secs=10,seed=sd*100+n,cset=2)
    if not L: continue
    A1,_=lst(z,[]) if 0 else ([],0); seq(z,L); A1,_=lst(z,[(1,0,0,0,0,0,0)]); seq(z,A1); z1=cpw(z)
    for r in range(3):
        if time.time()>te: break
        z=cpw(z1); yb(.3,-1); cm(.2748,.2800); L2,i2=snapb(z,0,.28213,25,secs=6,seed=sd*1000+n*10+r,cset=2,kind=0xA3,tx=2611,tz=615,tol=530)
        if not L2: print(sd,'no apple',i[3],i2[:2],flush=True); continue
        seq(z,L2); L2=A1+L2; yb(.7,-1); cm(.2832,.2862); L3,i3=snapb(z,1,.29315,40,secs=8,seed=sd*1000+n*10+r,cset=1); 
        if not L3: print(sd,'no ball2',i3[:2],flush=True); continue
        seq(z,L3); m=z.c.m; y=cpw(z); st=0
        for k in range(330):
            run(y,1)
            if y.v[4].st==APP and not st: st=k
        ap=[(round(t.pos[0]),round(t.pos[2])) for t in y.it if t.kind==0xA3 and t.state]; print(sd,'OK m %.4f'%m,len(L),len(L2),len(L3),'S3 runs at',st,'S3',SN[y.v[4].st],round(y.v[4].x),'S2',SN[y.v[5].st],'apple',ap,flush=True); O.append((L,L2,L3,st)); pickle.dump(O,open('s3_%d.p'%sd,'wb')); break
