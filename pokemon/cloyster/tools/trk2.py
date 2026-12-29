from B import *
n=sys.argv[1]; N=int(sys.argv[2]); a=int(sys.argv[3]); g=G('k'+sys.argv[2]+'_'+sys.argv[3],110); g.load(n); g.ev=dict(pickle.load(open('st/%s.p'%n,'rb'))[2]); R=[]
for i in range(130):
    c=cart(g.e); E,y,p=view(g.e); O,ay,ap=aim(g.e)
    R.append(dict(i=i,T=c['T'],q=c['blk']+c['p'],lat=c['lat'],eye=c['eye'],vy=y,vp=p,ay=ay,ap=ap,m={k:next(((m['x'],m['y'],m['z'],m['yaw'],m['at']) for m in g.mons() if m['o']==g.ev[k][2]),None) for k in(1,2,3)}))
    b='R'
    if N and i==a: b='R C_Left'
    if N and i==a+16+N: b='R C_Right'
    g.step(b)
pickle.dump(R,open('trk_%s_%d_%d.p'%(n,N,a),'wb')); g.e.close()
for i in(0,16,20,30,40,50,60,70,80,90,100,110,115,120): r=R[i]; print(N,a,i,r['T'],round(r['q'],4),round(r['lat'],3),[round(x) for x in r['eye']],'view %.2f %.2f aim %.2f %.2f'%(r['vy'],r['vp'],r['ay'],r['ap']))
