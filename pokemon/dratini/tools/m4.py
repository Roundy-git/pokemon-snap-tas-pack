from dr import *; import multiprocessing as mp
ki=lambda a,t:min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
def g(a):
    p,L0,T,seed=a; L.con(0,0,503); L.fixy(math.radians(238),-1)
    L.bounds(D_(np.array([p-.0001,.999,-3]+[0]*6,'f8')),D_(np.array([p+.0001,1,3]+[0]*6,'f8')),-189); o=np.zeros((500,16)); i,j=ki(0,.5*(T-L0)-.5),ki(2,.4*(T-3214))
    n=L.search(seed,9,i,i,j,j,2500,D_(o),500); o=o[:n]; o=o[np.argsort(-o[:,12])]; return a,KEY[i],KEY[j],o
if __name__=='__main__':
    J=[(p,L0,T,i) for i,(p,L0,T) in enumerate((p,q,T) for p in(.074,.0755,.077) for q in(3161,3162,3164) for T in(3274,3276,3278))]
    for a,k,j,o in mp.Pool(4).map(g,J,chunksize=1): print(a[:3],k[1],j[1],[(int(r[11]),round(r[12]),round(math.degrees(r[8]))%360,(round(r[5]),round(r[6])),round(r[3],2),round(r[4],2),int(r[14])) for r in o[:3]])
