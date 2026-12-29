from bot import *
def base(Tp=4172,a=70,b=60,f=0,dY=0,dP=0,tB=185,tA=77):
    # C-right (drift right a steps), C-right (back view b steps), C-left, C-left, C-left(side)
    s=3622+f; cb=[(s,'C_Right'),(s+15+a//2,'C_Right'),(s+30+a//2+b,'C_Left'),(s+45+a+b,'C_Left'),(Tp-232,'C_Left')]
    return dict(cb=cb,TL=Tp-216,TB=Tp-tB,TT=Tp-tB+6,TA=Tp-tA,TZ=Tp-tA+8,TP=Tp,YAW=2.92,PIT=-.0145)
def show(L,ph,th,every=12,lo=0):
    for l in L[::every]:
        if l[0]>lo: print(l[0],round(l[1][1],4),round(l[1][2],3),l[2] and [round(q,3) for q in l[2][:2]],l[2] and [round(q) for q in l[2][2]],[tuple(round(c) for c in g[0]) for g in l[3][-2:]],[tuple(round(c) for c in p) for p in l[4]])
    print(th,hits(L)); print(photo_info(ph),L[[l[0] for l in L].index(max(l[0] for l in L))][1])
if __name__=='__main__':
    e=Biz('b2'+sys.argv[1],secs=100); t0=time.time(); e.step(); P=base(**eval('dict(%s)'%sys.argv[2])); Tp=P['TP']
    L,ph,th,lg=ride(e,P,shots={P['TB']-2:'/srv/bz/w/b2_1.png',P['TA']-2:'/srv/bz/w/b2_2.png',Tp-2:'/srv/bz/w/b2_3.png'})
    show(L,ph,th,12,3900); print([ (l[0],round(l[1][1],4),round(l[1][2],3)) for l in L if l[0] in (3700,3800,Tp-240,Tp-216,Tp-68,Tp)]); pickle.dump((P,L,ph,lg),open('/srv/bz/j/b2%s.p'%sys.argv[1],'wb')); e.close()
