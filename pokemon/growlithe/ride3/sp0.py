from op import *
g=G('op',300); g.load('p486')
for m in (.17,.2,.23):
    while g.cart()['blk']+g.cart()['m']<5+m: g.step('R')
    s=pickle  # keep
    g.save('q%02d'%round(m*100)); print(g.z.blk+g.z.m,g.last,len(g.inp))
print([ (hex(m['id']),round(m['x']),round(m['z'])) for m in g.mons(range(1,2000))]); g.e.close()
