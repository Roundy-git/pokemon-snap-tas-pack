# several photos per run: re-score real end states moved by d frames. args: seed runs_glob n d1,d2,..
from s1 import *; import random,glob
sd=int(sys.argv[1]); random.seed(sd); n=int(sys.argv[2]); DS=[int(x) for x in sys.argv[3].split(',')]
R=[r for f in sorted(glob.glob('/tmp/w/hN_*.p')) for r in pickle.load(open(f,'rb')) if r['ph'] and r['shots']]; ph=[];K=[]
for r in R:
    p=r['ph'][0]; E=struct.unpack('>3f',p[8:20]); s=[getpk(p,i) for i in range(12)]; f=min(range(12),key=lambda i:abs(s[i][2])+1e9*(s[i][2]>300 or s[i][2]<200)); g=[i for i in range(12) if abs(s[i][1]+450)<3 and abs(s[i][3]-160)<3][0]; X,Y,Z=s[f][1:4]
    t0,m0=r['shots'][0][1],r['shots'][0][3]
    for d in DS:
        E2=eye_at(E[0]+.75*d)
        for _ in range(n):
            at,_q=aim_px(E2,(X,Y+66,Z),34.6+random.gauss(0,SX),16+random.gauss(0,SX)) if (SX:=2.0) else 0
            q=setpk(setpk(setf(p,8,*E2,*at),f,t=(t0+2*d)%150),g,t=(m0+.64*d)%50); ph.append(q); K.append((d,E2[0],(t0+2*d)%150,(m0+.64*d)%50))
T=time.time(); r=prun(ph); O=[(*k,a['score'],a['same']) for k,a in zip(K,r)]; pickle.dump(O,open(f'/tmp/w/jd_{sd}.p','wb')); print(len(R),len(O),time.time()-T)
