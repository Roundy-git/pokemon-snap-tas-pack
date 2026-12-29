from cs import *
import A
for b_,mm,j in ((4,.6523,0),(4,.9993,1),(5,.0814,0),(5,.1229,0),(5,.1605,0)):
    sp=min((s for s in A.spots(b_) if s[1]==j),key=lambda s:abs(s[0]-mm)); D=BL[b_]['D'][j]; p0=np.float32(sp[6]); hits=[]
    pp=p0
    for sg in (1,-1):
        q=p0
        for k in range(400):
            P.uni(D,float(q),0); 
            if PERR.value==sp[2]: hits.append((float(q)-float(p0))/float(np.spacing(p0)))
            q=np.nextafter(q,np.float32(2*sg))
    print(b_,sp[:3],sp[5:],'window ulps',min(hits,default=None),max(hits,default=None),len(hits),'ulp',np.spacing(p0))
