from raw import *; sys.path.insert(0,'/srv/bz'); from bot import photo_info
for v in ('v1','v2'):
    ph=pickle.load(open('/srv/bz/j/h2%s.p'%v,'rb'))[2]; p=photo_info(ph); E=p['E']; q=inv(E); g=sorted(p['g'],key=lambda g:g[2][2]); a=aims(E,near(SA,g[0]),near(SB,g[1]),200)[1]; r0=ph[:0x3a0]
    S=prun([setf(r0,8,*E,E[0]+20*math.cos(t)*math.sin(y),E[1]+20*math.sin(t),E[2]+20*math.cos(t)*math.cos(y)) for _,y,t in a]); print(v,[round(float(z),4) for z in q],[z[:2] for z in g],max((s['score'],s['clr'][:2]) for s in S))
