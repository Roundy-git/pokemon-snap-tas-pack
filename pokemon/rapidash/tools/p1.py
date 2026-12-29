from ph import *
st,k1,k2=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); d=D('p1'+st,st,secs=50); S=[]
while d.k<k2:
    d.steer(-3.04,.13,'',mx=60)
    if d.k>=k1 and (d.k-k1)%3==0: S.append(snap(d))
pickle.dump(S,open('sn_%s.p'%st,'wb')); d.e.close()
print(st,[(q[0]==0x270 and [round(v) for v in q[3:6]]) for q in S[0]['P']],flush=True)
sys.exit()
for s,b in zip(S,Pool(2).map(best,S)): print(s['k'],'%.3f'%s['p'],b[0],'yaw %.3f pit %.3f'%b[1:3],b[3:],flush=True)
