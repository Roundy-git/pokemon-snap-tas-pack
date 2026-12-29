from cs import *
R=pickle.load(open('ride0.p','rb')); PT=[]
for c,ps,_ in R:
    for q in ps:
        if q['beh']==3 and q['pf']&1 or q['beh']==3 and c['T']<5700 and q['pf']==1: PT.append((c['T'],q['x'],q['y'],q['z']))
P1=pickle.load(open('p1.p','rb'))
L=pickle.load(open('p2t.p','rb')); l=L[0]; s0=l[7]
# launch happened 14 steps before L[0]; compare: star moved 19.8*13 toward cart
PT=np.array(PT); print(PT[0],PT[-1],len(PT))
for q in PT[::25]: print([round(v) for v in q])
