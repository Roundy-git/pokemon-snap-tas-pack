import jo; from jo import *
S=pickle.load(open('/srv/jp/long.p','rb')); C_={'s':(5,12,26),'5':(3,0,24),'6':(3,0,24)}
ST={k:[(int(r[0]),dict(id=39,anim=C_[k][0],time=float(round(r[5]*2)/2)%N[C_[k][0]],pos=tuple(r[1:4]),yaw=float(r[4]),spec=C_[k][1],pose=C_[k][2])) for r in v] for k,v in S.items()}
def one(a):
    k,i=a; t,q=ST[k][i]; o=[]
    for m in(.395,.41):
        e=eye(m,0); s,mt=compose('cave',4,[q],e); c=centres(s)[0]; y,p=angles(e,c); r=fast(s,e,at_of(e,y,p),mt); o.append(r.clr[0]*min(1,r.clr[0]/max(1,r.tot[0])))
    return max(o)
if __name__=='__main__':
    R={}
    with Pool(4) as p:
        for k in 's56':
            v=np.array(p.map(one,[(k,i) for i in range(len(ST[k]))],chunksize=20)); R[k]=v; i=np.argsort(-v)[:18]; print(k,len(v),[(ST[k][x][0],ST[k][x][1]['time'],int(v[x])) for x in i],flush=True)
    pickle.dump(R,open('/srv/jp/en2h.p','wb'))
