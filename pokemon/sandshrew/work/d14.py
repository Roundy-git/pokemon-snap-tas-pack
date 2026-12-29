from ride import *
from aims import angles
b,af=sys.argv[1:3]
g=G('d14',90); g.load(b); w=ldb(open('st/%s.wb'%b,'rb').read()); S=pickle.load(open(af,'rb'))['S']
f0=g.step
def step(*a):
    n=f0(*a); c=g.cart(); z=g.z; q=angles(tuple(z.eye),tuple(z.at)); r=angles(tuple(c['eye']),tuple(c['at']))
    print(a,'n',n,'t',z.t,'last %.3f'%g.last,'m %.6f'%(z.m-c['m']),'sim %.4f %.4f game %.4f %.4f'%(q+r),'eye',[round(x-y,2) for x,y in zip(z.eye,c['eye'])],'di %d zoom %d zi %d shk %.1f'%(z.di,z.zoom,z.zi,g.shk),'vib %.2f'%z.vib); return n
g.step=step
ZE,i,note=feed(g,w,S,'d14',60); print(i,len(S),note[:10]); g.e.close()
