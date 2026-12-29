from sh import *
e=Biz('fin',secs=100); e.step(); O=aimrun(e,'/srv/bz/w/vb_90ff0.State',4644,range(4876,4883),off=(.11,86)); e.close(); pickle.dump(O,open('fin.sh','wb'))
for t,s,er,p,l in O: print(t,s['p'],[round(v,3) for v in er],p is not None,len(l),l[-15][1:],max(abs(a[1]) for a in l),max(abs(a[2]) for a in l))
