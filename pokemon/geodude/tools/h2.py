from b4 import *
def hb(Tp=4172,s=3677,a=112,c=231,tB=187,tA=85,z=12,dt=168,**k):
    P=dict(cb=[(s,'C_Right'),(s+a,'C_Right'),(Tp-c,'C_Right'),(Tp-dt,'C_Left'),(Tp-dt+17,'C_Right')],TL=Tp-c+14,TB=Tp-tB,TT=Tp-dt+32,TA=Tp-tA,TZ=Tp-tA+z,TP=Tp,YAW=2.92,PIT=-.0145); P.update(k); return P
n=sys.argv[1]; e=Biz('h2'+n,secs=100); e.step(); P=hb(**eval('dict(%s)'%sys.argv[2])); Tp=P['TP']
r=[]; L,ph,th,lg=ride(e,P,shots={P['TB']-2:'/srv/bz/w/%s_1.png'%n,P['TA']-2:'/srv/bz/w/%s_2.png'%n,Tp-2:'/srv/bz/w/%s_3.png'%n}); p=photo_info(ph); q=[l for l in L if l[0]<=Tp][-1]
print(sys.argv[2],[round(v,4) for v in q[1]],[round(v,1) for v in p['E']],round(p['yaw'],4),round(p['pit'],4),[g[:2] for g in p['g']],th,hits(L)); pickle.dump((P,L,ph,lg),open('/srv/bz/j/h2%s.p'%n,'wb')); e.close()
