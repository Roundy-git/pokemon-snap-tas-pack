# re-aim real end states of full.py runs. args: seed out n_aims sx sy [mx my]
from s1 import *; import random,glob
sd=int(sys.argv[1]); out=sys.argv[2]; n=int(sys.argv[3]); sx,sy=map(float,sys.argv[4:6]); mx,my=(map(float,sys.argv[6:8]) if len(sys.argv)>7 else (34.6,16.)); random.seed(sd)
R=[r for f in sorted(glob.glob(f'/tmp/w/{out}_*.p')) for r in pickle.load(open(f,'rb')) if r['ph'] and r['shots']]; ph=[];K=[]
for r in R:
    p=r['ph'][0]; E=struct.unpack('>3f',p[8:20]); s=[getpk(p,i) for i in range(12)]; f=min(range(12),key=lambda i:abs(s[i][2]-0)+1e9*(s[i][2]>300 or s[i][2]<200)); X,Y,Z=s[f][1:4]
    for _ in range(n):
        a=mx+random.gauss(0,sx); b=my+random.gauss(0,sy); at,_q=aim_px(E,(X,Y+66,Z),a,b); ph.append(setf(p,8,*E,*at)); K.append((r['shots'][0],r['q'],a,b))
t0=time.time(); r=prun(ph); O=[(a['score'],a['same'],*k) for k,a in zip(K,r)]; pickle.dump(O,open(f'/tmp/w/ja_{out}_{sd}.p','wb')); print(len(O),time.time()-t0)
