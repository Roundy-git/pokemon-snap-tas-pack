from B import *
w=sys.argv[1]; f='shots/F5310_1_y_-1_9_10_10_151.p'; b=pickle.load(open(f,'rb'))[2]
e=Biz('ck'+w,movie='/srv/bz/w/cl%s.bk2'%w,secs=115) ; pr=[]
marks=[2640,2640+487,2640+487+245,2640+487+245+132,2640+487+245+132+40]
for m in marks:
    while e.n<m+int(w): e.step('')
    c=cart(e); print(w,m,e.w(0x80040CF4),round(c['blk']+c['p'],4),round(c['lat'],3),flush=True)
P=e.rd(0x800B0598,0x3a0); print(w,'photo same',P[:32]==b[:32],sorted(P[32+24*i:56+24*i] for i in range(3))==sorted(b[32+24*i:56+24*i] for i in range(3))); e.close()
