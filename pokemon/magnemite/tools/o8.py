from o7 import *
terrain(False); p0,rate,na,seed,secs=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); mode=sys.argv[6]
i=lambda x,z,y,a=1,t=0,st=0:[x,z,y,a,t,st,0,0]
SC={'A':[i(-1063,-1115,3.76),i(-954,-684,1.3),i(-499,-437,0)],'M':[i(-795,-1468,2.49),i(-954,-684,1.3),i(-499,-437,0)]}
S=Scene(p0,SC[mode],-1,rate=rate); B=go7(S,na,seed,secs); pickle.dump((sys.argv,B),open('o8_%s_%s_%d_%d_%s.p'%(sys.argv[1],sys.argv[2],na,seed,mode),'wb')); print('##',sys.argv[1:],len(B),[int(b[0]) for b in B[:6]])
for v,q in B[:1]: show(S,q,na)
