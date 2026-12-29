# replay a .best into a state. argv: src best out
from lib import *
import sys; sys.path.insert(0,'/srv/bz'); from biz import Biz
src,b,out=sys.argv[1:4]; B=pickle.load(open(b+'.best','rb')); L0=pickle.load(open(src+'.sl','rb')); e=Biz('mk'+out,secs=60); e.step(); e.load('/srv/bz/w/%s.State'%src)
for q in B[1][len(L0):]: e.step(*q)
e.save('/srv/bz/w/%s.State'%out); pickle.dump(list(B[1]),open(out+'.sl','wb')); e.c={}; print(out,st(e)['T'],st(e)['p'],len(B[1])); e.close()
