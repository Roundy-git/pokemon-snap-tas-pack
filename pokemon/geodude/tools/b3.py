from b2 import *
def base(Tp=4172,a=100,b=30,c=236,d=0,dt=172,tB=186,tA=78,TLo=14,two=1):
    s=3622; cb=[(s,'C_Right'),(s+a,'C_Left'),(Tp-c,'C_Left')]
    if two: cb+=[(Tp-dt,'C_Left'),(Tp-dt+17+d,'C_Right')]
    return dict(cb=cb,TL=Tp-c+TLo,TB=Tp-tB,TT=Tp-tB+(dt and tB-dt+32+d if two else 6),TA=Tp-tA,TZ=Tp-tA+8,TP=Tp,YAW=2.92,PIT=-.0145)
if __name__=='__main__':
    n=sys.argv[1]; e=Biz('b3'+n,secs=100); e.step(); P=base(**eval('dict(%s)'%sys.argv[2])); Tp=P['TP']
    L,ph,th,lg=ride(e,P,shots={P['TB']-2:'/srv/bz/w/%s_1.png'%n,P['TA']-2:'/srv/bz/w/%s_2.png'%n,Tp-2:'/srv/bz/w/%s_3.png'%n})
    print(sys.argv[2]); show(L,ph,th,10 if len(sys.argv)<4 else int(sys.argv[3]),Tp-240); pickle.dump((P,L,ph,lg),open('/srv/bz/j/b3%s.p'%n,'wb')); e.close()
