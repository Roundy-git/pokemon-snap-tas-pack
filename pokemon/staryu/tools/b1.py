from A import *
J_=[(b_,s) for b_ in (4,5) for s in spots(b_) if s[5]>90 and (b_==4 and s[0]>.53 or b_==5 and s[0]<.5)]
print(len(J_)); sec=float(sys.argv[1])
with mp.Pool(4) as p: r=p.map(job,[(b_,s,k,sec,0) for b_,s in J_ for k in range(4)],1)
B={}
for x in r:
    k=(x[1],round(x[2][0],4),x[2][1]); 
    if k not in B or x[0]>B[k][0]: B[k]=x
L=sorted(B.values(),key=lambda a:-a[0]); pickle.dump(L,open('b1.p','wb'))
for x in L[:25]: v=x[3]; print(round(x[0]),x[1],'m%.4f j%d lv%d J%.0f'%(x[2][0],x[2][1],x[2][2],x[2][5]),'lat%.2f phi%.2f beh%d az%.2f r%.0f view %.2f %.2f'%(v[0],v[1],v[2]+1,v[3],v[4],v[6],v[7]),'clr',x[6][3::5],'tot',x[6][2::5],x[7])
