from syn import *
tag=sys.argv[1]; w=wb(open('st/w_%s.wb'%tag,'rb').read()); w.nrand=0; back=int(open('st/back_%s'%tag).read()); z=runa(w,[(0,0,0)]*5+[(0x2000,0,0)]*(back-5)); e=z.cam[0]; X=pickle.load(open('PH_%s.p'%tag,'rb'))
for x in X[:4:2]: e2,at,*_=view_of(x[0]); print('photo aim',round(math.atan2(at[0]-e2[0],at[2]-e2[2]),4),round(math.asin((at[1]-e2[1])/20),4),e2-np.array(e))
Y=[-1.71+.004*i for i in range(-10,11)]; T=[-.026+.006*j for j in range(-7,8)]
Q=prun([rec(z,e,at_of(e,y,p)) for p in T for y in Y],n=4)
print('      ',[round(y,3) for y in Y][::4])
for j,p in enumerate(T): print(round(p,3),[q['score']-6000 for q in Q[j*len(Y):(j+1)*len(Y)]])
