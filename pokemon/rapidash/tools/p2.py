from ph import *
import time
# p2.py snapfile y0 p0 w rounds stepskip main
f,y0,p0,w,R,sk=sys.argv[1],*map(float,sys.argv[2:5]),int(sys.argv[5]),int(sys.argv[6]); S=pickle.load(open(f,'rb'))[::sk]; main=int(sys.argv[7],16) if len(sys.argv)>7 else 0xba30; T=time.time()
B=[(0,y0,p0)]*len(S)
for r in range(R):
    J=[(i,B[i][1]+w*a/2,B[i][2]+w*.7*b/2) for i in range(len(S)) for a in (-2,-1,0,1,2) for b in (-2,-1,0,1,2)]
    O=prun([rec(S[i],y,p,main) for i,y,p in J],n=3)
    for (i,y,p),o in zip(J,O):
        if o['score']>B[i][0]: B[i]=(o['score'],y,p,o['same'],o['clr'][:5],o['tot'][:5])
    w*=.4
for s,b in zip(S,B): print(s['k'],'%.3f'%s['p'],b[0],'yaw %.3f pit %.3f'%b[1:3],b[3:],flush=True)
print('%.0f s'%(time.time()-T))
pickle.dump((S,B),open(f+'.best','wb'))
