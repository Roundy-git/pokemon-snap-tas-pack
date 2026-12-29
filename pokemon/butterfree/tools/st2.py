from luck import *
w=int(sys.argv[1]); src=sys.argv[2]; who=sys.argv[3]; lo,hi=int(sys.argv[4]),int(sys.argv[5]); out=sys.argv[6]; back=int(sys.argv[7]) if len(sys.argv)>7 else 90
t0=time.time(); r=Run('l%d'%w,115); pre='/srv/bz/w/%s_pre%d.State'%(out,w)
r.load(src); a=r.abc()[who]; s0=r.steps(); print('start',s0,{k:(round(v['q'],3),v['hov'],v['c']) for k,v in r.abc().items()})
# find the draw: run once until who leaves hover, remembering step; first go to `back` inputs before it
hist=[]; washov=a['hov']; n=0
while n<1100:
    r.step('R'); n+=1
    if n%2==0:
        h=r.abc()[who]['hov']
        if washov and not h: break
        washov=h
nd=n; print('draw at input',nd,'q %.4f'%r.abc()[who]['q'],'c',r.abc()[who]['c'],'cart',r.blk(),cart(r.e)[0],'t%d'%(time.time()-t0),flush=True)
r.load(src); 
for i in range(nd-back): r.step('R')
r.save(pre); k=w; best=(9999,)
while time.time()-t0<98:
    r.load(pre); off=2*(k%25); ln=1+k//25; n=0; h=True
    while n<back+60:
        r.step('' if off<=n<off+ln else 'R'); n+=1
        if n>back-20 and n%2==0 and not r.abc()[who]['hov']: break
    v=r.abc(); c=v[who]['c']; d=0 if lo<=c<=hi else min(abs(c-lo),abs(c-hi)); print(k,c,end=' ',flush=True)
    if d<best[0]: best=(d,k,c)
    if d==0: r.save('/srv/bz/w/%s_%d.State'%(out,k)); print('\nGOOD',k,c,{z:(round(q['q'],4),q['hov'],q['c']) for z,q in v.items()},'cart',cart(r.e)[0],flush=True); break
    k+=4
print('\nbest',best); r.e.close()
