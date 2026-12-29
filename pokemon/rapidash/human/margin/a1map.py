# first apple: when does runner 2 stop, for each throw step and aim?
from hm import *
from ph import *
tag,ks,ys=sys.argv[1],eval(sys.argv[2]),eval(sys.argv[3]); h=H('a1'+tag,secs=100); T=time.time(); R=[]
for y in ys:
    for k1 in ks:
        if time.time()-T>62: break
        h.load(); 
        while h.k<k1: h.step('',0,y if h.k<7 else 0)
        h.step('A'); h.step('A')
        while h.k<96: h.step('R' if h.k<79 else '')
        s=[(v[0],v[3],v[4]) for v in h.ev if v[1]==P2 and v[2]==5]; R.append((y,k1,s[:2])); print(y,k1,s[:2],[ (v[0],v[2]) for v in h.ev if v[1]==P2][:3],flush=True)
h.e.close(); pickle.dump(R,open('a1map_%s.p'%tag,'wb'))
