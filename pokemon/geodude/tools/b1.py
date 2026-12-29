from bot import *
e=Biz('b1'+sys.argv[1],secs=100); t0=time.time(); e.step(); X=int(sys.argv[2])
Tp=4178; P=dict(cb=[(3752+X,'C_Left'),(3790+X,'C_Left'),(Tp-205,'C_Right')],TL=Tp-190,TB=Tp-174,TT=Tp-168,TA=Tp-77,TZ=Tp-70,TP=Tp,YAW=2.92,PIT=-.0145)
L,ph,th,lg=ride(e,P,shots={Tp-176:'/srv/bz/w/b1_1.png',Tp-79:'/srv/bz/w/b1_2.png',Tp-2:'/srv/bz/w/b1_3.png'})
for l in L[::6]:
    if l[0]>3740: print(l[0],round(l[1][1],4),round(l[1][2],3),l[2] and [round(q,3) for q in l[2][:2]],l[2] and [round(q) for q in l[2][2]],[tuple(round(c) for c in g[0]) for g in l[3][-2:]],[tuple(round(c) for c in p) for p in l[4]])
print(th,hits(L)); print(photo_info(ph)); pickle.dump((P,L,ph,lg),open('/srv/bz/j/b1.p','wb')); print(time.time()-t0); e.close()
