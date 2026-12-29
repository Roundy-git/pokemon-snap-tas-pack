from dr import *
import multiprocessing as mp
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
def ki(a,t): return min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
CON=545
def go(a):
    p,my,fy,tm,tf,cl,secs,seed,af=a; L.con(cl[0],cl[1],CON); L.fixy(math.radians(my),math.radians(fy))
    L.bounds(D_(np.array([p-.0002,.999,-10]+[0]*6,'f8')),D_(np.array([p+.0002,1,10]+[0]*6,'f8')),-187); o=np.zeros((500,16)); i,j=ki(0,tm),ki(af,tf)
    n=L.search(seed,secs,i,i,j,j,2500,D_(o),500); o=o[:n]; return a,o[np.argmax(o[:,12])] if n else None,n
if __name__=='__main__':
    J=[]
    cl=eye(.0705,1.)
    for my,fy,LL in [(238,261,3162),(238,282,3168),(238,292,3166),(238,85,3160),(238,45,3164)]:
        for TP in (3272,3274,3276,3278):
            for p in(.084,.0865,.089,.0915): J.append((p,my,fy,.5*(TP-LL)+.5,.4*(TP-3214)+.4,(cl[0],cl[2]),2.6,len(J),2))
    R=mp.Pool(4).map(go,J,chunksize=1)
    for a,o,n in sorted([r for r in R if r[1] is not None],key=lambda z:-z[1][12])[:18]: print('p%.4f my%d fy%d tm%.1f tf%.1f'%a[:5],int(o[11]),round(o[12]),'yaw %.3f pit %.3f M(%.0f,%.0f)'%(o[3],o[4],o[5],o[6]),'cl',int(o[13]),int(o[14]),'bob%.0f'%o[2],n)
