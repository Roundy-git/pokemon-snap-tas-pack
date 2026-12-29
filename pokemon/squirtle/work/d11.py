from ride import *
import sys
g=G('d11',90); g.load(sys.argv[1]); w=ldb(open('st/%s.wb'%sys.argv[1],'rb').read()); L=pickle.load(open(sys.argv[2],'rb'))
f0=g.step
def step(*a):
    n=f0(*a); c=g.cart(); z=g.z
    print(a,'n',n,'t',z.t,'last %.3f'%g.last,'nH',len(g.H),'m %.6f'%(z.m-c['m']),'at',[round(p-b-(q-r),3) for p,b,q,r in zip(z.at,z.eye,c['at'],c['eye'])],'y',round(z.eye[1]-c['eye'][1],2),'pitch %.4f ay %.3f ax %.3f yaw %.3f di %d turn %d'%(z.pitch,z.ay,z.ax,z.yaw,z.di,z.turn),c['shs'][:3]); return n
g.step=step
ZE,i,note=feed(g,w,L,'d11',float(sys.argv[3])); print(i,len(L),note[:20]); g.e.close()
