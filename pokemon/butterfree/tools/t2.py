from thr import *
t0=time.time(); r=Thr('l1',112); r.load('/srv/bz/w/R43D_5_0.State'); s0=r.steps(); last=None
while r.steps()-s0<470:
    r.step('R'); a=r.abc(); k=tuple((a[x]['hov'],a[x]['c'] if not a[x]['hov'] else 0) for x in 'ABC' if x in a)
    if k!=last: print(r.steps()-s0,'n',r.n if hasattr(r,'n') else '','prog %.4f'%cart(r.e)[0],{x:(round(a[x]['q'],3),a[x]['hov'],a[x]['c']) for x in a},flush=True); last=k
r.e.close()
