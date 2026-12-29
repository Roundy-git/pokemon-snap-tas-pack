from dr import *
import multiprocessing as mp
L.con.argtypes=[ct.c_double]*3; L.fixy.argtypes=[ct.c_double]*2
def go(a):
    seed,lo,hi,secs,b,it=a; L.con(0,0,502); L.bounds(D_(np.array(lo+[0]*6,'f8')),D_(np.array(hi+[0]*6,'f8')),-187); o=np.zeros((500,16)); n=L.search(seed,secs,RG[0][0]+45,RG[0][0]+62,*b,it,D_(o),500); return o[:n]
if __name__=='__main__':
    B0=RG[2][0]
    A=[(100+i,[.066,.9,-10],[.1,1,10],52,(B0+20 if i<3 else RG[0][0],B0+45 if i<3 else RG[1][1]),6000) for i in range(4)]
    O=np.concatenate(mp.Pool(4).map(go,A)); O=O[np.argsort(-O[:,12])]; pickle.dump(O,open('s3.p','wb')); print(len(O))
    R=prun([row(o) for o in O[:40]],n=3)
    for o,r in sorted(zip(O[:40],R),key=lambda z:-z[1]['score'])[:16]: print(int(o[11]),r['score'],r['same'],'p %.4f lat %.2f bob %.1f yaw %.3f pit %.3f main(%.0f,%.0f) y%.2f fy%.2f'%tuple(o[:9]),KEY[int(o[9])],KEY[int(o[10])],'cl',int(o[13]),r['clr'][1])
