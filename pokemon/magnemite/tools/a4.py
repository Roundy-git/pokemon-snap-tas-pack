from sg import *
e=Biz('a4'+sys.argv[1]); e.load(S+'r1_%s.State'%sys.argv[2]); c=Ctl(e); O=[]
c.step(sys.argv[1])
for i in range(330):
    c.step(); s=st(e); O.append((s['p'],s['c'],s['eye'],s['yaw'],s['k']))
    if s['k']!=5: break
pickle.dump(O,open('a4_%s_%s.p'%(sys.argv[1],sys.argv[2]),'wb')); print(sys.argv[1:],[(round(o[0],4),round(o[1],3),[round(v) for v in o[2]],round(o[3],2)) for o in O[::30]])
e.close()
