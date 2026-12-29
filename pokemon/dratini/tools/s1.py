from dr import *
import multiprocessing as mp
def go(a):
    seed,lo,hi,secs,b=a; L.bounds(D_(np.array(lo+[0]*6,'f8')),D_(np.array(hi+[0]*6,'f8')),-188.4); o=np.zeros((500,16)); n=L.search(seed,secs,*RG[0],*b,1500,D_(o),500); return o[:n]
if __name__=='__main__':
    A=[(i,[.045,0,-8],[.115,1,8],52,(0,RG[2][1])) for i in range(4)]
    O=np.concatenate(mp.Pool(4).map(go,A)); O=O[np.argsort(-O[:,12])]; pickle.dump(O,open('s1.p','wb')); print(len(O))
    R=prun([row(o) for o in O[:24]],n=3)
    for o,r in zip(O[:24],R): print(int(o[11]),r['score'],r['same'],'p %.4f lat %.2f bob %.1f yaw %.3f pit %.3f main(%.0f,%.0f) y%.2f fy%.2f'%tuple(o[:9]),KEY[int(o[9])],KEY[int(o[10])],'cl',int(o[13]),int(o[14]),'dm %.0f df %.0f'%(math.dist(eye(*o[:2])[::2],o[5:7]),math.dist(eye(*o[:2])[::2],FXP[::2])))
