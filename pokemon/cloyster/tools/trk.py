from B import *
n=sys.argv[1]; g=G('t'+n,200); g.load(n); g.ev=dict(pickle.load(open('st/%s.p'%n,'rb'))[2]); R=[]
for i in range(175):
    c=cart(g.e); R.append(dict(i=i,T=c['T'],df=g.e.w(0x80040CF8),q=c['blk']+c['p'],lat=c['lat'],eye=c['eye'],at=c['at'],m={k:next((( m['x'],m['y'],m['z'],m['yaw'],m['at']) for m in g.mons() if m['o']==g.ev[k][2]),None) for k in(1,2,3)}))
    g.step('R')
pickle.dump(R,open('trk_%s.p'%n,'wb')); g.e.close()
