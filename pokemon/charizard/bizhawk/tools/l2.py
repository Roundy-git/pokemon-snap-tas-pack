from land import *
run=sys.argv[1]; As=[int(x) for x in sys.argv[2].split(',')]; L=Land('m',run); o={}
for nA in As: r=L.go(nA); o[nA]=r[0]; print(nA,r[1:5])
pickle.dump(o,open('/srv/bz/w/base_%s.p'%run,'wb')); L.e.close()
