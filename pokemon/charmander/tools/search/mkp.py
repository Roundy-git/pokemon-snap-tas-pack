from photo import *
# make a .p (no inputs) for a bare state so photo.py can test it
n=sys.argv[1]; lt=int(sys.argv[2]); P=L('mk'+n,'/srv/bz/w/%s.State'%n,50); [P.step() for _ in range(6)]; P.settle(14); c=capS(P); P.e.close(); f=final(c,[]); print(n,'T',c[0]['T'],round(f[0]),f[2] and (f[2][:2],f[2][2][1:4])); pickle.dump(([],lt,[],f[0],c.tobytes()),open(n+'.p','wb'))
