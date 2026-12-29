from rd import *
S=[(open(f'/srv/bz/w/gr1/{i}.ram','rb').read()) for i in range(5)]; S=[(extract(b),b) for b in S]
for x in (-.1,-.05,0,.03,.06,.09,.12,.2):
    print(x,end=' ')
    for y in (-.06,0,.06,.12,): L.setopt(0,C.c_double(x),C.c_double(y)); q=[tuple(map(int,rep(i,s,b,0))) for i,(s,b) in enumerate(S)]; print([a[0] for a in q],sum(a[2] for a in q),end=' | ')
    print()
