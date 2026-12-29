from win import *
D={44:(159,48,157),52:(137,31,45),64:(345,298,187),70:(181,79,222),87:(353,11,295),92:(210,120,309),112:(113,82,27),129:(42,102,205),132:(18,187,341),155:(246,148,238),160:(164,316,354)}
r=math.radians
def f(a):
    J,x,z,yb=a; A,M_,B=D[J]; best=bestT(1391,x,z,[r(M_),r(A),r(B if yb is None else yb),1.0],Qs=(.397,.403,.409),Ts=(1534,)); return a,best
if __name__=='__main__':
    G=[(J,x,z,yb) for J in D for x,z in((2534,-3662),(2534,-3648),(2550,-3655)) for yb in (None,)]+[(J,2534,-3655,yb) for J in D for yb in (0,90,180,270)]
    with mp.Pool(4) as p: R=p.map(f,G,1)
    R.sort(key=lambda a:-a[1][0])
    for a,b in R[:26]: print(a,round(b[0]),b[2:])
    print({J:round(max(b[0] for a,b in R if a[0]==J)) for J in D})
