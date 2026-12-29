# lattice search: only aims the zoomed stick can reach. args: seed secs outfile-of-states(H seeds optional)
import sys,pickle,struct,math,random,time,os,glob; sys.path[:0]=['/tmp/w/emu','/srv/bz']
a=sys.argv; sys.argv=['x']; from s1 import *; import tr
random.seed(int(a[1])); TL=float(a[2]); T0=time.time(); SRC=a[3:] 
ST=[];Hs=[]
if SRC[0].endswith('.p'): ST,Hs=pickle.load(open(SRC[0],'rb'))
else:
    for g in SRC:
        for f in sorted(glob.glob(f'/tmp/w/{g}_*.p')):
            for i,r in enumerate(pickle.load(open(f,'rb'))):
                if r['ph'] and r['shots'] and 738<=r['shots'][0][4][2]<=752 and r['shots'][0][2]<-2112: ST.append((f[7:-2],i,r))
B=[]
for f,i,r in ST:
    p=r['ph'][0]; E=struct.unpack('>3f',p[8:20]); y0,p0=tr.view(struct.unpack('>6f',p[8:32])); s=getpk(p,0); B.append((p,E,y0,p0,(s[1],s[2]+66,s[3])))
def toL(j,px,py): p,E,y0,p0,T=B[j]; at,_=aim_px(E,T,px,py); y,q=tr.view((*E,*at)); return j,round((y-y0)/-.0003125),round((q-p0)/.0001875)
def pho(L): j,n,m=L; p,E,y0,p0,T=B[j]; y=y0-.0003125*n; q=p0+.0001875*m; return setf(p,8,*E,E[0]+20*math.cos(q)*math.sin(y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(y))
S={}
def ev(L):
    L=[x for x in set(L) if x not in S]
    for x,s in zip(L,prun([pho(x) for x in L])): S[x]=(s['score'],s['clr'][1]/max(1,s['tot'][1]))
rnd=lambda:toL(random.randrange(len(ST)),random.uniform(33,39.5),random.uniform(16,18.8))
ev([toL(h[2],h[3],h[4]) for h in sorted(set(Hs),reverse=True)[:1100]]+[rnd() for _ in range(700)])
while time.time()-T0<TL:
    top=sorted(S,key=lambda x:S[x],reverse=True)[:70]; L=[]
    for _ in range(1000): j,n,m=random.choice(top); g=random.choice((1,2,5)); L.append((j,n+round(random.gauss(0,g)),m+round(random.gauss(0,g*1.6))))
    ev(L+[rnd() for _ in range(350)]); print(len(S),round(time.time()-T0),[(s,sum(v[0]==s for v in S.values())) for s in(4530,4520,4510,4500,4490,4480)],flush=True)
    pickle.dump((ST,S),open(f'/tmp/bk/latev_{a[1]}.p','wb'))
for x in sorted(S,key=lambda x:S[x],reverse=True)[:12]: print(S[x],ST[x[0]][:2],x[1:],ST[x[0]][2]['shots'][0][1:5])
