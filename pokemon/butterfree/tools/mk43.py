from luck import *
r=Run('l0',60); base=pickle.load(open('/srv/bz/bfw/log_b2.p','rb')); r.start('/srv/bz/w/bfR_b2.State',base); n=0
while r.blk()!=3: r.step('' if n==195 else 'R'); n+=1
for i in range(4): r.step('R')
a=r.abc(); print(n,r.steps(),{k:(round(v['q'],3),v['c']) for k,v in a.items()}); r.save('/srv/bz/w/R43.State')
s0=r.steps()
while r.steps()-s0<620: r.step('R')
r.save('/srv/bz/w/R43b.State'); print('inputs since entry',r.e.n,'cart',r.blk(),cart(r.e)[0],{k:(round(v['q'],3),v['hov'],v['c']) for k,v in r.abc().items()}); r.e.close()
