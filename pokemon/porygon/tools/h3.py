import h1,sys
from h1 import *
_l=h1.lim
def lim2(v,mr):
    v=_l(v,mr); v[12]=min(2445,max(2380,v[12])); v[13]=min(2705,max(2630,v[13])); v[9]=max(ZM,v[9]); return v
ZM=2935
h1.lim=lim2
def go3(a):
    global ZM; ZM=a[2]; return h1.go(a[:2])
if __name__=='__main__':
    with Pool(4) as p: R=p.map(go3,[(1,(4.255,4.268),2935),(2,(4.262,4.275),2935),(3,(4.27,4.285),2935),(4,(4.262,4.278),2880)])
    for r in R: r.sort(key=lambda x:-x[1]); print(len(r)); [print('  ',round(x[0]),*x[1:]) for x in r[:5]]
