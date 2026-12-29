from spawn import *
s,i,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); g=G('dc%d'%sd,55); g.load(s); q=cand(bytes(g.z),i,sd,n=1,secs=9)[0]; print(q[1],q[3],q[4]); O=OFFW[5]
z=cpy(g.z)
for u in q[2][:-1]: co.step(z,*u)
r=co.step(z,*q[2][-1]); it=co.throw(z,r); S=[]
for f in range(q[3]+12):
    e=co.itstep(z.blk,it); S.append((e,it.state,*[round(v) for v in it.pos]))
play(g,q[2]); 
for k in range(q[3]+2):
    I=[(t['st'],round(t['p'][0]-O[0]),round(t['p'][1]),round(t['p'][2]-O[1])) for t in g.items()]
    if k%16==0 or k>q[3]-6: print(k,I,S[k])
    g.step('')
g.e.close()
