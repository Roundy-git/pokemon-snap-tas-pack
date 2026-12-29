from o1 import *
import o1
def go2(a):
    p,my,fy,tm,tf,cl,secs,seed,af=a; L.con(cl[0],cl[1],502); L.fixy(math.radians(my),math.radians(fy))
    L.bounds(D_(np.array([p-.0002,.999,-10]+[0]*6,'f8')),D_(np.array([p+.0002,1,10]+[0]*6,'f8')),-189); o=np.zeros((500,16)); i,j=ki(0,tm),ki(af,tf)
    n=L.search(seed,secs,i,i,j,j,2500,D_(o),500); o=o[:n]; return a,o[np.argmax(o[:,12])] if n else None,n
if __name__=='__main__':
    J=[]
    for TP in (3272,3274,3276,3278):
        for p0,cl in((.0737,(-5531.,-868.)),(.0765,(-5498.,-833.)),(.0751,(-5514.,-850.))):
            p=p0-(3278-TP)*.000179; J.append((p,238,261,.5*(TP-3162)+.5,.4*(TP-3214)+.4,cl,8,len(J),2))
    R=mp.Pool(4).map(go2,J,chunksize=1)
    for a,o,n in sorted([r for r in R if r[1] is not None],key=lambda z:-z[1][12]): print('p%.4f my%d fy%d tm%.1f tf%.1f'%a[:5],int(o[11]),round(o[12]),'yaw %.3f pit %.3f M(%.0f,%.0f)'%(o[3],o[4],o[5],o[6]),'cl',int(o[13]),int(o[14]),'bob%.0f'%o[2],n)
