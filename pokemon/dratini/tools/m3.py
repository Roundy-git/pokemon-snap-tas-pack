from dr import *; import multiprocessing as mp
ki=lambda a,t:min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
def g(a):
    p,L0,fy,T,seed=a; L.con(0,0,502); L.fixy(math.radians(238),math.radians(fy)); bob={3274:0,3276:0,3278:0,3280:0}
    L.bounds(D_(np.array([p-.0001,.999,-3]+[0]*6,'f8')),D_(np.array([p+.0001,1,3]+[0]*6,'f8')),-189); o=np.zeros((500,16)); i,j=ki(0,.5*(T-L0)+.5),ki(2,.4*(T-3214)-.0)
    n=L.search(seed,6,i,i,j,j,2500,D_(o),500); return a,max(o[:n,12])
if __name__=='__main__':
    J=[(p,L0,fy,T,i) for i,(p,(L0,fy),T) in enumerate((p,q,T) for p in(.072,.0735,.075,.0765) for q in((3162,261),(3164,45)) for T in(3274,3276,3278,3280))]
    for a,b in mp.Pool(4).map(g,J,chunksize=1): print(a[:4],round(b))
