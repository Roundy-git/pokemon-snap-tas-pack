from B import *
L=lines(); e=Biz('t16',secs=80); e.step(); e.load('/srv/bz/w/M8000.State')
for i in range(8000,8700):
    e.step(*L[i])
    if i%25==0 or i>8690: c=cart(e); print(i,c['T'],round(c['eye'][0]),round(c['eye'][1]),round(c['eye'][2]),round(c['lat'],3),round(c['m'],3))
