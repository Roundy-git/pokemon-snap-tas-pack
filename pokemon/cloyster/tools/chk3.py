from B import *
w=int(sys.argv[1]); b=pickle.load(open('shots/F5310_1_y_-1_9_10_10_151.p','rb'))[2]
e=Biz('cm%d'%w,'/srv/bz/w/cl%d.bk2'%w,stop=False,secs=170)
for i in range(3560+w): e.q('A')
e.c={}; P=e.rd(0x800B0598,0x3a0); print(w,'movie file: photo same',P[:32]==b[:32],sorted(P[32+24*i:56+24*i] for i in range(3))==sorted(b[32+24*i:56+24*i] for i in range(3)),flush=True); e.shot('/srv/bz/w/clm%d.png'%w); e.close()
