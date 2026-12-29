from dr import *; import multiprocessing as mp
ki=lambda a,t:min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
def g(a):
    p,tf,tm,my,fy,seed=a; L.con(0,0,503); L.fixy(math.radians(my) if my>=0 else -1,math.radians(fy) if fy>=0 else -1)
    L.bounds(D_(np.array([p-.001,.999,-10]+[0]*6,'f8')),D_(np.array([p+.001,1,10]+[0]*6,'f8')),-189); o=np.zeros((500,16)); i,j=ki(0,tm),ki(2,tf)
    n=L.search(seed,7,i,i,j,j,2500,D_(o),500); o=o[:n]; o=o[np.argsort(-o[:,12])]; return a,KEY[i][1],KEY[j][1],o
if __name__=='__main__':
    Q=[(224,214,24.,55.5),(224,214,24.,56.),(224,214,24.8,56.5),(224,214,24.8,57.),(224,214,24.8,55.5),(224,214,25.6,56.5),(224,214,25.6,56.),(246,201,24.8,55.5),(246,201,25.6,56.5),(246,201,25.2,56.),(246,201,24.8,55.),(246,201,25.6,56.)]
    J=[(p,tf,tm,my,fy,i) for i,(p,(my,fy,tf,tm)) in enumerate((p,q) for p in(.0735,.0755,.077) for q in Q)]
    for a,i,j,o in mp.Pool(4).map(g,J,chunksize=1): print(a[:5],[(int(r[11]),round(r[12]),(round(r[5]),round(r[6])),round(r[3],3),round(r[4],3),'bob%.0f'%r[2]) for r in o[:3]])
