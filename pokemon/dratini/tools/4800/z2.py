import pickle,struct,sys,math,numpy as np
from dr import prun, look
def fx(p,y,pt):
    E=look(p)[0]; return p[:8]+struct.pack('>6f',*E,E[0]+20*math.cos(pt)*math.sin(y),E[1]+20*math.sin(pt),E[2]+20*math.cos(pt)*math.cos(y))+p[0x20:]
if __name__=='__main__':
    K,PH,F,LG,R=pickle.load(open('z1_%s.p'%sys.argv[1],'rb'))
    for (d,T),X in zip(K,F):
        if d not in eval(sys.argv[2]): continue
        r0=prun([fx(X,*look(X)[1:])],n=1)[0]; G=[(y,p) for y in np.arange(-.186,-.146,.002) for p in np.arange(-.02,.36,.02)]; r=prun([fx(X,y,p) for y,p in G],n=4); Q=sorted(zip(G,r),key=lambda z:-z[1]['score'])[:1000]
        s1=[g for g,q in Q[:12]]; G2=sorted({(round(y+a*.0005,5),round(p+b*.005,4)) for y,p in s1 for a in(-2,-1,0,1,2) for b in(-2,-1,0,1,2)}); r2=prun([fx(X,y,p) for y,p in G2],n=4); A=sorted(list(zip(G,r))+list(zip(G2,r2)),key=lambda z:-z[1]['score'])
        print(d,T,'orig',r0['score'],'top',[(round(float(g[0]),4),round(float(g[1]),3),q['score']) for g,q in A[:8]],'n800',sum(q['score']>=4800 for g,q in A),'n790',sum(q['score']>=4790 for g,q in A),flush=True)
        pickle.dump(A,open('z2_%d.p'%d,'wb'))
