from z5 import *
o=pickle.load(open(glob.glob('best/06170*')[0],'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0; z=steps(w,o[1],o[2],o[3])[1]; print('old plan, new guess',6300-geo(z)[0])
