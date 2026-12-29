from sr import *
w=ldw('w_M1.p'); w.nrand=0
for s in (3,1,2):
    O=pickle.load(open('fin_M1_%d.p'%s,'rb')); O.sort(key=lambda o:o[0]-o[3])
    for o in O[:3]:
        z=replay(w,o[1],o[2]); b=shot(z,exact=False); e=eye(z); az=[math.atan2(v.x-e[0],v.z-e[2]) for v in z.v]; rel=lambda a:round((a-az[0]+math.pi)%(2*math.pi)-math.pi,2)
        print(b[0],sd(b[3]),'|',desc(z),'\n   az',[rel(a) for a in az],'aim',rel(b[1]),round(b[2],2),'pit',[round(math.atan2(v.y+30-e[1],math.hypot(v.x-e[0],v.z-e[2])),2) for v in z.v],'an',[(v.an,round(v.at)) for v in z.v],'y',[round(v.y) for v in z.v],'sep',[round(math.dist((z.v[i].x,z.v[i].z),(z.v[j].x,z.v[j].z))) for i,j in((0,1),(0,2),(1,2))])
