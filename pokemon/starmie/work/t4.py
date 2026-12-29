# seeds at the exits for each pause length, R held all the way
from B import *
import pickle,time
w=int(sys.argv[1]); PS=[40,42,44,46,48,50,52,54,56,58,47,61][w::4]; L=lines(); e=Biz('t4_%d'%w,secs=112); e.step(); R={}
for P in PS:
    e.load('/srv/bz/w/M8000.State'); seq=L[8000:8068]+[("",0,0)]*(P-1)+L[8110:8380]+[L[8380-3]]*160
    # hold the state at 8230 region; log every step from first R
    log=[];
    for i,x in enumerate(seq):
        e.step(*(x if x[0]=='R' or i<68+P+200 else ('R',0,0)))
        if i>68+P+100: s=stars(e); c=cart(e); log.append((i,c,{k:v for k,v in s.items() if k[0]==121}));
        if i>68+P+300 and all(s[121,k]['fl']==0 for k in(1,2,3) if (121,k) in s): break
    R[P]=log
pickle.dump(R,open('t4_%d.p'%w,'wb')); e.close()
