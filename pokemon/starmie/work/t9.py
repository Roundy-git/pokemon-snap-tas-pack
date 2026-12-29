from B import *
import pickle,time,random
w=int(sys.argv[1]); secs=float(sys.argv[2]); random.seed(w+int(sys.argv[3])); L=lines(); e=Biz('t9_%d'%w,secs=int(secs+25)); e.step(); R=[]; t0=time.time()
def seqof(P,rs,rl=None):
    # P pause length; rs: frames after unpause when R starts; rl: optional release (start,len) after unpause
    tail=[list(x) for x in L[8111:8470]]
    for i in range(len(tail)):
        if rs is not None and 'Z' not in tail[i][0] and 'C_' not in tail[i][0]:
            tail[i][0]='R' if i>=rs and not(rl and rl[0]<=i<rl[0]+rl[1]) else ''
    return L[8000:8068]+[("",0,0)]*(P-1)+[L[8110]]+[tuple(x) for x in tail]
if __name__=='__main__':
    while time.time()-t0<secs:
        P=random.randint(36,126); rs=random.choice([2,20,40,60,80,100]); 
        e.load('/srv/bz/w/M8000.State'); a={}
        for i,x in enumerate(seqof(P,rs)):
            e.step(*x)
            if i>66+P+30:
                n=e.w(0x802D3848)
                if n and n not in a: a[n]=i   # frame (one step each)
                if n==3: c=cart(e); break
        if len(a)<3: R.append((P,rs,a)); continue
        A,B_,C=a[1],a[2],a[3]; R.append((P,rs,B_-A,C-B_,C-A,round(c['m']+c['blk'],3)))
    e.close(); pickle.dump(R,open('t9_%d.p'%w,'wb'))
