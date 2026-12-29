import pickle,sys,os
# tr2p.py OUT_I N : turn the best N saved tries into OUT_I_t<n> states
n,N=sys.argv[1],int(sys.argv[2]); F=pickle.load(open(n+'.tries','rb')); F.sort(key=lambda y:-y[3])
for i,y in enumerate(F[:N]):
    t='%s_b%d'%(n,i); r=os.system('cp %s /srv/bz/w/%s.State'%(y[5],t)); pickle.dump(y[:5],open(t+'.p','wb')); print(t,round(y[3]),'plan',y[2],'inputs',len(y[0]),'copy',r)
