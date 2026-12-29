from ge import *
from scipy.optimize import fsolve
B9=[r for r in pickle.load(open('/tmp/w/t9.p','rb'))]
def inv(E):
    g=fsolve(lambda q:[eye(*q)[i]-E[i] for i in range(3)],[.9375,.13,9.]); return list(g)
def near(S,p): # packed photo state -> index
    n=len(S)-86; return min(range(n),key=lambda i:(S[i][0]!=p[0])*99+abs(S[i][1]-p[1])+.02*math.dist(S[i][2:5],p[2])+abs((S[i][5]-p[3]+math.pi)%(2*math.pi)-math.pi))
def aims(E,ia_,ib_,top=60,n=16000):
    q=inv(E); dy,dp_=.0003125,.0001875; R=[]
    for y in np.arange(2.9,2.94,dy*2):
        for p in np.arange(-.026,-.003,dp_*3): R.append((score(1,q+[y,p],[ia_,ib_])[0],y,p))
    R.sort(reverse=True); 
    C=[(score(1,q+[y+i*dy,p+j*dp_],[ia_,ib_])[0],y+i*dy,p+j*dp_) for _,y,p in R[:60] for i in(-1,0,1) for j in(-2,-1,0,1,2)]
    C=sorted(set(C),reverse=True)[:top]; return q,C
def report(E,pa,pb,top=60,sa=None,sb=None):
    ia_,ib_=near(SA,pa),near(SB,pb); q,C=aims(E,ia_,ib_,top)
    sa=sa or tuple(pa[:2])+tuple(pa[2])+(pa[3],); sb=sb or tuple(pb[:2])+tuple(pb[2])+(pb[3],)
    S=prun([photoE(E,y,p,sa,sb) for _,y,p in C]); z=sorted([(s['score'],s['clr'][1],s['clr'][0],s['tot'][0],round(c[1],5),round(c[2],5)) for s,c in zip(S,C)],reverse=True)
    return [round(v,4) for v in q],SA[ia_][6],SB[ib_][6],z
if __name__=='__main__':
    for r,s in B9[:8]: print([round(float(x),4) for x in r[:5]],SA[int(r[5])][6],SB[int(r[6])][6],s['score'],s['clr'][:2],[round(v,1) for v in eye(*r[:3])])
    for f in sys.argv[1:]:
        import sys as _; sys.path.insert(0,'/srv/bz'); P,Lg,ph,lg=pickle.load(open('/srv/bz/j/%s.p'%f,'rb')); from bot import photo_info
        p=photo_info(ph); g=sorted(p['g'],key=lambda g:g[2][2]); r=report(p['E'],g[0],g[1]); print(f,'E',[round(v,1) for v in p['E']],[float(v) for v in r[0]],r[1:3],[tuple(float(v) for v in z) for z in r[3][:3]])
