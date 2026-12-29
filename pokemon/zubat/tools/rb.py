from w2 import *; from oracle import prun,setf
exec(open('ra.py').read().split('# put LOW')[1].split('Q=[]')[0].join(['#','']))
J=[tuple(a.split(',')) for a in sys.argv[1:]]; Q=[];K=[];X=[]
st=.003; N=12
for i,(f,hl,lw) in enumerate(J):
    x=[x for x in sorted(pickle.load(open(f,'rb')),key=lambda x:-x[0][1]) if abs(x[2][0]['HL'][2]-float(hl))<1 and abs(x[2][0]['LOW'][2]-float(lw))<1][0]; X.append(x)
    for a in range(-N,N+1):
        for b in range(-N,N+1): K.append((i,a,b)); Q.append(mk(x[3],x[2][0]['LOW'][-1],.085+a*st,.485+b*st))
R=prun(Q,n=4); M=np.zeros((len(J),2*N+1,2*N+1))
# main = most centre pixels; if another Zubat beats LOW it is not a LOW photo
for k,o in zip(K,R): c=o['ctr'][:3]; M[k[0],k[1]+N,k[2]+N]=o['score'] if c[0]>=max(c[1:]) and c[0]>0 else 0
for i,j in enumerate(J):
    m=M[i]; best=[]
    for a in range(1,2*N):
        for b in range(1,2*N): w=m[a-1:a+2,b-1:b+2]; best.append((w.min(),m[a,b],round(.085+(a-N)*st,4),round(.485+(b-N)*st,4)))
    best.sort(reverse=True); print(j,'max',m.max(),'robust',best[:4],'thr',[round(v,4) for v in X[i][1][1:4]],flush=True)
    top=np.argwhere(m>=m.max()-10); print('   near max:',[(round(.085+(a-N)*st,4),round(.485+(b-N)*st,4)) for a,b in top][:8])
