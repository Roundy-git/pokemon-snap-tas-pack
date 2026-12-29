# spn.py proc mins : real rides through block 0 with a few random dashes and view turns, so the Bulbasaurs wander differently; saves the state at the end of block 0
from ds import *; import random
pr,mins=int(sys.argv[1]),float(sys.argv[2]); rg=random.Random(time.time()*7+pr); t00=time.time(); os.makedirs('sp',exist_ok=True)
g=G('sq%d'%pr,mins*60+60); n=0
while time.time()-t00<mins*60-25:
    g.load('s0'); L=[]; lim=.965+.02*rg.random(); hold=rg.random()<.4; q=[]; k=0
    # plan: dash pieces and pairs of view turns at random steps
    mode=rg.choice(['dash','turn','both']); 
    while not(g.z.blk==0 and g.z.m>lim or g.z.blk==1) and k<4200:
        if not q:
            r=rg.random()
            if mode!='turn' and r<.02: q=['R']*rg.randint(5,120)
            elif mode!='dash' and r<.03: 
                for c in ('C_Left','C_Right')*rg.randint(1,6): q+=[('R ' if rg.random()<.5 else '')+c]+['']*16
            else: q=['']
        g.step(q.pop(0)); k+=1
    if g.err>1.5 or g.z.blk!=0: print('bad',g.err,flush=True); continue
    while q and g.z.m<.99: g.step(q.pop(0))
    w=world(g); nm='sp%d_%d'%(pr,int(time.time())%100000); g.save(nm); open('sp/%s.wb'%nm,'wb').write(bytes(w)); n+=1; print(round(time.time()-t00),nm,mode,k,round(g.z.m,3),round(g.err,2),dsc(w),flush=True)
g.e.close()
