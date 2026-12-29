from lp import *
w=int(sys.argv[1]); P=L('m%d'%w,'/srv/bz/w/kick.State',60); P.wait(w); a=aim(P.e); t0=P.T(); p0=gp(P); P.step(sys.argv[2]); r=[]
for i in range(60): 
    P.step(); r.append((P.T()-t0,round(gp(P),4),round(view(P.e)[1],2),round(aim(P.e)[1],2)))
    if i==int(sys.argv[3]): P.e.save('/srv/bz/w/s1_%d.State'%w); s=capS(P); pickle.dump((s.tobytes(),P.T(),gp(P)),open('s1_%d.p'%w,'wb')); pickle.dump(P.inp,open('s1_%d.inp'%w,'wb')); print('saved T',P.T(),gp(P),aim(P.e)[1:],pokes(P.e,(600,))[:1])
print(w,t0,p0,a[1:],r[::4]); P.e.shot('/srv/bz/w/m%d.png'%w); P.e.close()
