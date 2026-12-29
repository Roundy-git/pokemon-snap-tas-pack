from ann import *
tag=sys.argv[1]; secs=float(sys.argv[2]); sd=int(sys.argv[3]); n=int(sys.argv[4]); K=int(sys.argv[5]); side=eval(sys.argv[6]) if len(sys.argv)>6 else [0,1,2,3,4,5,6]
R=pickle.load(open('ann_%s.p'%tag,'rb'))
with Pool(n) as p: Q=[x for r in p.starmap(run,[((sd+k,secs,side,(-2300,700),292),R[k%K][1]) for k in range(n)]) for x in r]
print('new',[round(q[0]) for q in Q]); R=sorted(R+Q,key=lambda x:-x[0])[:20]; pickle.dump(R,open('ann_%s.p'%tag,'wb'))
for f,S in R[:3]: print(*desc(f,S),round(S['pitch'],2))
