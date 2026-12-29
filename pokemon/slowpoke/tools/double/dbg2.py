from snipe import *
L=pickle.load(open('gd_s1.pk','rb')); b=SB('dbg','gd_s1.State',secs=50); s=b.st(); q=[]
for i in range(60):
    b.e.step('',-60 if i>10 and i<40 else 0,0); s=b.st(); pv=b.e.rf(0x80382CC8); w=solve(b.e,s,(5510,0,-2436)); c=cur(b.e,s['E']); q.append((i,s['T'],round(s['yaw'],4),round(pv,4),round(s['yaw']-pv,4),round(s['yaw']+pv,4),round(w[0],4),round(c[0],4)))
print(*q[::3],sep='\n'); b.e.close()
