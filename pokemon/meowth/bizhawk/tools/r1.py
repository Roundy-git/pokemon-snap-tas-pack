import sys,pickle,math,random,struct,os; sys.path[:0]=['/srv/bz','/tmp/w/emu']
import tr; from bzemu import *; from oracle import prun,setf,getpk
ST,H=pickle.load(open('/tmp/bk/aims_3.p','rb')); h=max(h for h in H if h[0]>=4520); r=ST[h[2]][2]; CK=pickle.load(open('/srv/bz/w/ck_sd2.State.p','rb'))
ev={f:(b,x,y) for f,b,x,y in r['log']}; st0=min(ev); I=[];c=('',0,0)
for f in range(max(ev)+1): c=ev.get(f,c); I.append(c)
Zf=next(f for f in range(1700,len(I)) if all('Z' in I[f+j][0].split() for j in range(6))); A=next(f for f in range(Zf,len(I)) if 'A' in I[f][0].split()); S=Zf-14; SV='/srv/bz/w/r1.State'
b=Bz(100,every=True); b.wait(); b.load('/srv/bz/w/ck_sd2.State'); print('ck frame',b.fc,S)
# state file is taken while waiting at the start of that frame: continue with the logged inputs
while b.fc<S: b.go(*I[b.fc]); b.wait()
b.save(SV); print('seed now',hex(b.w(0x80040F40))); b.close(); os.system('chown ubuntu '+SV)
def pulse(p):
    J=[I[f] for f in range(S,A+14)]
    for f,x,y in p: J[f-S]=(J[f-S][0],x,y)
    return J
E=lambda p:struct.unpack('>6f',p[8:32])
O={'base':[]}
for k,(x,y) in {'-x':(-16,0),'+x':(16,0),'-y':(0,-16),'+y':(0,16),'-x-y':(-16,-16),'-x+y':(-16,16),'+x-y':(16,-16),'+x+y':(16,16)}.items():
    for n in(3,6,9): O[f'{k}{n}']=[(f,x,y) for f in range(Zf-n,Zf)]
T={k:pulse(v) for k,v in O.items()}
for f in range(Zf+20,A): T[f'f{f}']=pulse([(f,40,40)])
ph,lg=tr.run(SV,S,T,'r1',t=170); print(len(ph),len(T),ph['base'][:0x3a0]==r['ph'][0])
y0,p0=tr.view(E(r['ph'][0])); V={k:((lambda v:((v[0]-y0)/-.0003125,(v[1]-p0)/.0001875))(tr.view(E(ph[k])))) for k in ph}
SF=[int(k[1:]) for k in V if k[0]=='f' and V[k][0]>30]; print('sampled',SF); OK={k:V[k] for k in O if k in V and E(ph[k])[:3]==E(ph['base'])[:3]}; print({k:(round(a,2),round(c,2)) for k,(a,c) in OK.items()})
from aims_util import aim_px
e=E(r['ph'][0]); s=getpk(r['ph'][0],0); at,_=aim_px(e[:3],(s[1],s[2]+66,s[3]),h[3],h[4]); y,q=tr.view((*e[:3],*at)); a0=(y-y0)/-.0003125; c0=(q-p0)/.0001875
def cam(a,c): y=y0-.0003125*a; q=p0+.0001875*c; return (e[0]+20*math.cos(q)*math.sin(y),e[1]+20*math.sin(q),e[2]+20*math.cos(q)*math.cos(y))
# every aim the stick can reach near the pocket
L=[(k,round(a0+da-a),round(c0+dc-c)) for k,(a,c) in OK.items() for da in(-1,0,1) for dc in(-1,0,1)]
L+=[('pk',random.gauss(0,.4),random.gauss(0,.4)) for _ in range(500)]
C=[(a0+n,c0+m) if k=='pk' else (OK[k][0]+n,OK[k][1]+m) for k,n,m in L]
R=prun([setf(r['ph'][0],8,*e[:3],*cam(*x)) for x in C]); print('target %.3f %.3f'%(a0,c0),'pocket',sum(s['score']>=4520 for l,s in zip(L,R) if l[0]=='pk'),'/500')
g=[(l,x) for l,x,s in zip(L,C,R) if l[0]!='pk' and s['score']>=4520]; print(g); print([(l,s['score']) for l,s in zip(L,R) if l[0]!='pk' and s['score']>=4500])
pickle.dump(dict(I=I,S=S,Zf=Zf,A=A,O=O,OK=OK,SF=SF,g=g,L=L,C=C,R=[s['score'] for s in R],a0=a0,c0=c0,r=r),open('/tmp/bk/r1.p','wb'))
