from ann import *
tag=sys.argv[1]; side=eval(sys.argv[2]); mind=float(sys.argv[3]); secs=float(sys.argv[4]); sd=int(sys.argv[5]); pw=int(sys.argv[6]) if len(sys.argv)>6 else 4
with Pool(pw) as p: R=[x for r in p.map(run,[(sd+k,secs,side,(-2300,700),mind) for k in range(pw)]) for x in r]
R.sort(key=lambda x:-x[0]); pickle.dump(R[:20],open('ann_%s.p'%tag,'wb')); print(len(R),[round(x[0]) for x in R[:14]])
for f,S in R[:4]: print(*desc(f,S))
