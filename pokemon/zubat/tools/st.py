from rng import *
# find gap that holds best, from z38 save (block3 .80)
e=Biz('st',secs=600); e.step(); 
def g(): return e.rf(0x80366BA4)
for gap in (15,16,17,18):
  for h in (1,2):
    e.load('/srv/bz/w/z38.State'); e.step(); L=[]; b=['C_Left','C_Right']
    for i in range(20): e.step()
    p=g(); 
    for i in range(gap*10):
        r=i%gap; e.step(b[(i//gap)%2] if r<h else ''); L.append(g()-p); p=g()
    M=L[gap*4:]; print(gap,h,'rate',sum(M)/len(M),'moves',[i%gap for i,x in enumerate(M) if x>0][:12],'sizes',[round(x*1e4,2) for x in M if x>0][:6],flush=True)
e.close()
