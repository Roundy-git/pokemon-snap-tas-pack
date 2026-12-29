import sys,glob; from gq import *
D={}
for f in glob.glob('*.rec'):
    try: REC=pickle.load(open(f,'rb'))[0]
    except Exception: continue
    for t in REC:
        r=REC[t]
        if len(r)!=4 or not isinstance(r[2],dict) or r[1]>.02: continue
        for i,m in r[2].items():
            if m[0]<0 or m[0]==12: continue
            yw=m[3]; d=[a-b for a,b in zip(m[4],m[5])]; s,c=math.sin(yw),math.cos(yw); p=(d[0]*c-d[2]*s,d[1],d[0]*s+d[2]*c); k=int(round(m[1]*2)); 
            if math.hypot(p[0],p[2])>.3 and m[0]!=9: continue
            D.setdefault(m[0],{}).setdefault(k,[]).append(p)
N=[60,104,96,60,32,120,80,60,104,80,88,72,80,160]; o=''
for a in range(14):
    if a in D:
        ks=sorted(k for k in D[a] if k<=N[a]); M=np.array([np.median(np.array(D[a][k]),0) for k in ks]); A=np.stack([np.interp(range(N[a]+1),ks,M[:,c]) for c in range(3)],1); 
        sp=max(np.abs(np.array(D[a][k])-np.median(np.array(D[a][k]),0)).max(0).max() for k in ks); print(a,len(ks),'of',N[a],'range',A.min(0).round(1),A.max(0).round(1),'spread',round(float(sp),2))
    else: A=np.array([[0,43.2,0]]); print(a,'missing')
    o+='static const float O%d[]={'%a+','.join('%.2ff'%x for x in A.ravel())+'};\n'; N[a]=len(A)
o+='static const float*OFFS[14]={'+','.join('O%d'%a for a in range(14))+'};\nstatic const int OFFN[14]={'+','.join(map(str,N))+'};\n'; open('offq.h','w').write(o)
