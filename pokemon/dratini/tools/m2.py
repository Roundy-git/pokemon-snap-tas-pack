from mm import *
if __name__=='__main__':
    P=mp.Pool(4)
    for n,dt,fy in (('L3162',0,261),('L3164',-1,45)):
        for T in (3276,3278):
            E,tm,tf=FR[T]; import ai
            for dp in (-.002,-.001,0,.001,.002,.003):
                pass
    # eye offsets along the rail
    def off(dp): a=eye(.0739,1.);b=eye(.0739+dp,1.); return (b[0]-a[0],b[2]-a[2])
    print({dp:off(dp) for dp in(-.001,.001,.002)})
