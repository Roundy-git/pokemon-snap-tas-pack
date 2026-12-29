from ctl import *
L=pickle.load(open('cal.p','rb'))
# tracker replay
st={}; prev={}
for i,(sn,T,s,d,b,P) in enumerate(L):
    for k,(an,at,x,z,yaw,pr) in P.items():
        if k in prev and (an!=prev[k][0] or at<prev[k][1]-1):
            o=st.get(k); kind=int(an==WALK)
            if kind and o and o[0]==1 and o[1]==1: st[k]=[1,2,o[2]]; continue
            blocked = o and o[0]==1 and T-o[2]<143
            st[k]=[kind,1,T]
            # actual choice
            j=min(i+24,len(L)-1); ch=None
            if kind and k in L[j][5]:
                q=L[j][5][k]; y0=prev[k][4]; h=math.atan2(q[2]-x,q[3]-z); dd=[abs((h-y0-a+math.pi)%(2*math.pi)-math.pi) for a in (-math.pi/3,-2*math.pi/3,math.pi/2)]; ch=int(np.argmin(dd)) if math.hypot(q[2]-x,q[3]-z)>2 else 'blk'
            # seed 3 steps back
            s0=L[i-3][2]; ds=[L[m][3] for m in range(i-3,min(i+4,len(L)))]
            ok=[m for m in range(0,40) if (lambda r: r==(-1 if not kind else ch))(outcome(adv(s0,m))[0])]
            print(sn%16,'T',T,'beh',k,'blocked' if blocked else '','idle' if not kind else ch,'at %.1f'%at,'draws around',ds,'Rb',[int(L[m][4]) for m in range(i-3,min(i+4,len(L)))],'match',ok[:14])
    prev=P
