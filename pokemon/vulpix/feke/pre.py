import pickle,glob,sys
f=sorted(glob.glob('/srv/v/pool/'+sys.argv[1]))[-1]; o=pickle.load(open(f,'rb')); v=pickle.load(open('/tmp/L2_s2.p','rb')); print(f,o)
pickle.dump((o[0],[(0,20,0,0,32768,0,0)]+[tuple(x) for x in o[1]],o[2],v[3]+[v[1][0]],0),open('/tmp/S2r.p','wb'))
