from hum import *
T=[dict(tag='clean%d'%i,fl=[474,536,598],ap=622,c1=1131,c2=c2,xf=xf,dr=30,z=140,s=232,x0=358.98,y0=-46.1,y1=-.016,q=.772,rec=1) for i,(c2,xf) in enumerate([(1163,98.6),(1164,99.7)])]
R=go(T,'clean',t=100); pickle.dump((T,R),open('/tmp/w/bz/clean.p','wb'))
for t in T: r=R[t['tag']]; print(t['tag'],r.get('i'),info(r['p']),len(r['in']),min(r['in']),max(r['in']))
