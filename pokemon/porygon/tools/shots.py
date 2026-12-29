import pickle as _pk
def shots(src,Ts,y=-.46,p=.15,out='phr.p'):
    PH=0x800B0598; R={}
    for T in Ts:
        ld(src); n=T-tk()
        if n>0: zaim(y,p,n,pr=0)
        print('snap',tk(),P(),[(q[1],q[4]) for q in pk()]); stp('Z A'); stp('Z A')
        for i in range(4): stp('Z')
        R[T]=e.rd(PH,0x3a0)
    _pk.dump(R,open('/tmp/w/'+out,'wb'))
