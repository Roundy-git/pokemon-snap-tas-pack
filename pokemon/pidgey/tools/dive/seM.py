from pdM import *
seed=int(sys.argv[1]); secs=float(sys.argv[2]); con=eval(sys.argv[3]); L.setcon(*con); tag=sys.argv[4]; L.setal.argtypes=[ct.c_double]*2; o=eval(os.environ.get('OPT','(0,0,0)')); L.setone(o[0]); L.setal(o[1],o[2])
R=[]
for mi in ((2,1,0) if len(sys.argv)<6 else eval(sys.argv[5])):
    r=search(seed,secs,mi,2500); R.append((mi,r))
    r=r[np.argsort(-r[:,9])][:5]; print(mi,len(r),[(int(x[9]),round(x[0]),[int(v+.5) for v in x[3:6]],[round(v) for v in x[6:9]]) for x in r],flush=True)
pickle.dump(R,open('/tmp/w/se_%s_%d.p'%(tag,seed),'wb'))
