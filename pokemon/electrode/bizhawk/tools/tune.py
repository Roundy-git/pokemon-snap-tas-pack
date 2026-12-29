import sys; sys.path[:0]=['/tmp/w/bz','/tmp/w/emu']; from sm import *
sd,lim=sys.argv[1],float(sys.argv[2]); P=json.loads(sys.argv[3]); r=Run('t'+sd); O=[]; t0=time.time()
for a in P:
    O.append(r.go(dict(T=831,A=1001.5,yaw=-1.458,pit=-.0365,X=870,L=836,**{}) | a,state='/srv/bz/w/seed_%s.State'%sd)); pickle.dump(O,open('/tmp/w/bz/tu_%s.p'%sd,'wb'))
    if time.time()-t0>lim: break
r.e.close()
