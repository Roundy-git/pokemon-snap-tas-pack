from jy import *; import sys
a=int(sys.argv[1]);lo,hi=float(sys.argv[2]),float(sys.argv[3]);mode=int(sys.argv[4]); o=search(a,int(sys.argv[5]),28,lo,hi,mode,it=1500); o=o[np.argsort(-o[:,5]*1-o[:,6]*.5)]; pickle.dump(o,open('/tmp/w/s4_%s.p'%sys.argv[6],'wb')); print('J%d'%(a+1),lo,hi,mode,len(o),[(r[5],round(r[6]),r[[0,1,2,3,4,9]].round(4).tolist(),r[7:9].tolist()) for r in o[:4]])
