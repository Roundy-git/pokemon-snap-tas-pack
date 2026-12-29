from p6 import *
from collections import defaultdict
src=sys.argv[1:]
import p5
class Fk: pass
for s in src:
    t=pickle.loads(pickle.load(open(s+'.p','rb'))); st=t[3][3]; g=GW(*GO[3][:3],BOX[3],yaw=GO[3][3:]); lev=[(tuple(float(v) for v in st[3:6]),())]; print(s,st)
    for d in range(1,6):
        nx=[]; good=[]
        for q,h in lev:
            for ch in range(3):
                n,v=g.walk(q,ch,144); v=tuple(float(a) for a in v); nx.append((v,h+(ch,)))
                b=max((F3(*g.walk(q,ch,k)[1]),k) for k in range(16,145,16)); good.append((round(b[0]),h+(ch,),b[1],[round(float(a),2) for a in g.walk(q,ch,b[1])[1]]))
        good.sort(reverse=True); print(' walks',d,'n',len(nx),'>-70:',sum(a[0]>-70 for a in good),good[:4]); lev=nx
