import pickle,shutil,sys
a,b=sys.argv[1:]; t=list(pickle.loads(pickle.load(open('/tmp/m/%s.p'%a,'rb')))); f='/srv/bz/w/%s_base.State'%b; shutil.copy(t[0],f); t[0]=f; pickle.dump(pickle.dumps(tuple(t)),open('/tmp/m/%s.p'%b,'wb')); print(b,len(t[1]))
