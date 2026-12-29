from lib import *
e=open_('s5'); e.load(W+'k2.State'); 
for i in range(19): e.step()
for i in range(3): e.step('',0,-60)
e.step('B',0,-60)
for i in range(60):
    e.step()
    if i>26 and i%2==0: print(i,T(e),[(x['id'],x['st'],[round(v) for v in x['p']],hex(e.w(x['o']+0x50))) for x in items(e)],[(b,hex(q['anim']),round(q['at'],1)) for b,q in mons(e).items() if b<4])
e.close()
