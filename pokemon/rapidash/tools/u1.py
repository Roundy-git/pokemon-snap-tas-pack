from drv import *
s=sys.argv[1]; d=D('u1'+s,s,secs=60); o=None
print(d.info())
while d.k<int(sys.argv[2]):
    d.step('R' if len(sys.argv)<4 else sys.argv[3].replace('_',''))
    v=d.c['blk']+d.c['p']
    if d.k%5==0: print(d.k,'%.4f %.2f'%(v,d.c['lat']),d.E.round(),'%x'%0,[(round(q['pp'])) for q in d.P if q['beh']==1])
print(d.info()); print(d.ev[-8:]); d.e.close()
