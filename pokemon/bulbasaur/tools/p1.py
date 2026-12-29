from G import *
import rate
tag,mode=sys.argv[1],sys.argv[2]; t,v,b,T0,*_=pickle.load(open('fl_%s.p'%tag,'rb')); TP=T0+int(b[2])
g=P('p'+tag+mode); g.load(tag); L=[]; g.on=lambda s:L.append(full(s)) if s.T%2==0 else 0
print(tag,mode,'T0',T0,'photo T',TP,'cam plan',v[:5].round(3).tolist(),b[4:19].round(1).tolist()); print(g.desc())
while g.T<TP+8:
    k=len(g.inp)
    if mode=='s': b_=('C_Left','C_Right')[(k//18)%2] if k%18==0 else ''
    elif mode=='r': b_=('C_Right','C_Left')[(k//18)%2] if k%18==0 else ''
    elif mode=='n': b_=''
    elif mode=='o': b_='C_Left' if k==0 else ''
    elif mode=='p': b_='C_Right' if k==0 else ''
    g.step(b_)
    if g.T%60<2: print(g.T,'q%.4f lat%.3f yaw%.2f'%(*g.q(),view(g.e)[1]))
f=min(L,key=lambda f:abs(f['T']-TP)); print('real',[tuple(round(a,1) for a in r) for r in rate.mm(f,rate.AI)],'q%.4f lat %.3f eye %.1f'%(*f['q'],f['c']['eye'][1]))
pickle.dump(L,open('log_p%s%s.p'%(tag,mode),'wb'))
for lab,ql,qh,ll,lh in(('here',f['q'][0]-.001,f['q'][0]+.001,max(0,f['q'][1]-.01),f['q'][1]+.01),('any',1.36,1.39,0,.35)):
    s,c=rate.cam(rate.mm(f,rate.AI),ql,qh,ll,lh,f['c']['eye'][1]-1,f['c']['eye'][1]+1,600,2500); print(lab); rate.show(s,c)
g.e.close()
