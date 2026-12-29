from drv import *
s,seq,rk=sys.argv[1],sys.argv[2],int(sys.argv[3]); d=D('u2'+seq,s,secs=50); print(seq,d.info()); k0=d.k; p0=0
ev={8+22*i:('C_Left' if c=='L' else 'C_Right') for i,c in enumerate(seq)}
while d.k<int(sys.argv[4]):
    b=[v for k,v in ev.items() if k<=d.k-k0<k+3]; d.step(((b[0]+' ') if b else '')+('R' if d.k<rk else ''))
    if d.k%8==0: v=d.c['blk']+d.c['p']; print(d.k,'%.4f %.2f %.2f'%(v,d.c['lat'],d.aim[0]),d.E.round().astype(int).tolist(),[round(q['pp']) for q in d.P if q['beh']==1])
print(d.info()); d.e.close()
