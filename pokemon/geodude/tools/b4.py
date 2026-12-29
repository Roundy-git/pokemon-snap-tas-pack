from b3 import *
def base(Tp=4172,a=107,b=40,c=231,d=0,dt=168,tB=179,tA=83,TLo=14,x=0,**k):
    s=3622; cb=[(s,'C_Right'),(s+a,'C_Right'),(s+a+17+b,'C_Left'),(s+a+34+b,'C_Left'),(Tp-c,'C_Left'),(Tp-dt,'C_Left'),(Tp-dt+17+d,'C_Right')]
    P=dict(cb=cb,TL=Tp-c+TLo,TB=Tp-tB,TT=Tp-dt+32+d,TA=Tp-tA,TZ=Tp-tA+8,TP=Tp,YAW=2.92,PIT=-.0145); P.update(k); return P
def main(n,s):
    e=Biz('b4'+n,secs=100); e.step(); P=base(**eval('dict(%s)'%s)); Tp=P['TP']
    L,ph,th,lg=ride(e,P,shots={Tp-2:'/srv/bz/w/%s_3.png'%n})
    q=[l for l in L if l[0]<=Tp][-1]; q2=[l for l in L if l[0]>=Tp+1][0]
    p=photo_info(ph); print(s,'| cart',[round(v,5) for v in q[1]],[round(v,5) for v in q2[1]],'E',[round(v,2) for v in p['E']],round(p['yaw'],5),round(p['pit'],5),p['g'],th,hits(L),flush=True)
    pickle.dump((P,L,ph,lg),open('/srv/bz/j/b4%s.p'%n,'wb')); e.close()
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
