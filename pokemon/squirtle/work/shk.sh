timeout 60 python3 ride.py c0 d0 Q:q1.p Q:q2.p | grep steps; timeout 50 python3 ride.py d0 d0b W:75 | cut -c1-150; python3 - <<'P'
import pickle
R=pickle.load(open('/srv/v/d0b.rec','rb'))[0]
for k in sorted(R)[25:42]: x=R[k]; print(k,'last %.3f'%x[1],'shk %.3f'%x[4],[round(v,1) for v in x[2][2][3]],hex(x[2][2][10])[-4:],x[2][2][2],'S3',x[2][4][1],x[2][4][2])
print([(k,round(R[k][4],2)) for k in sorted(R)[-14:]])
P
