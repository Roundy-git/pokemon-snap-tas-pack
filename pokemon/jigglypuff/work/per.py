import pickle,numpy as np
D=pickle.load(open('/srv/jp/D.p','rb'))
S0=3358
def ser(o,a,b):
    d=D[o]; T=sorted(t for t in d if a<=t<b); X=[]
    for t in T:
        m=d[t]; off=(1000,0,6000) if m['z']>3000 or abs(m['z'])>3000 else (0,0,0)
        X.append([m['x']-off[0],m['y'],m['z']-off[2],m['yaw'],m['at'],int(m['an'],16)])
    return np.array(T),np.array(X)
if __name__=='__main__':
    for o,a in(('s8024ee10',3360),('s802372c8',3530),('s80229240',3775)):
        T,X=ser(o,a,4800); g=np.arange(T[0],T[-1]+1); Y=np.stack([np.interp(g,T,X[:,k]) for k in range(3)],1)
        r=[]
        for L in range(60,700): r.append((np.abs(Y[L:]-Y[:-L]).max(),L))
        print(o,sorted(r)[:5],'x range',Y[:,0].min(),Y[:,0].max(),'miss',len(g)-len(T), np.unique(np.diff(X[:60,4]).round(2),return_counts=True))
        i=np.argsort(-Y[:,0])[:3]; print(g[i],Y[i])
