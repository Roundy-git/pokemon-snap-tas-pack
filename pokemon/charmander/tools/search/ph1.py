from photo import *
# ph1.py STATE : photo of one state by full name
n=sys.argv[1]; tag,I=n.rsplit('_',1)
import photo
o=pickle.load(open(n+'.p','rb')); pickle.dump(o,open('PH%s_0.p'%n,'wb')); os.system('cp /srv/bz/w/%s.State /srv/bz/w/PH%s_0.State'%(n,n)); do('PH'+n,0,dz=(22,30))
