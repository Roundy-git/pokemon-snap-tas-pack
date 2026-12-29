import pickle,glob,math
exec(open('jan.py').read().split("print('cols")[0].replace('joint_','j2_'))
print('all',line(R),max(q[0] for q in R)); rel=lambda q:(q[7]-math.atan2(-2110-q[6][0],770-q[6][1]))%6.283
for n,f in(('d',lambda q:int(q[9]//10)*10),('sep',lambda q:int(q[10]//2)*2),('relyaw',lambda q:int(rel(q)/.785)),('beat',lambda q:q[8]),('d,sep',lambda q:(int(q[9]//15)*15,int(q[10]//4)*4))):
    D={}
    for q in R: D.setdefault(f(q),[]).append(q)
    for k,v in sorted(D.items()): print(n,k,line(v))
for q in sorted(R,key=lambda q:-q[0])[:12]: print(q[:4],[round(v,1) for v in(q[4],q[5],*q[6],rel(q),q[8],q[9],q[10])])
