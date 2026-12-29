from b2 import *
C.setkind.argtypes=[ip,dp,dp]
def wr(a): return (a+math.pi)%(2*math.pi)-math.pi
def job2(a):
    blk,sp,k,al,ah,seed,secs=a; setsp(blk,sp); C.setkind((ct.c_int*3)(*k),(d_*3)(*al),(d_*3)(*ah)); v=(d_*20)(); E=(d_*3)(); D=(d_*12)(); o=(ct.c_int*15)(); mi=ct.c_int()
    s=C.run(seed,secs,v,E,D,o,ct.byref(mi)); return s,blk,sp,k,list(v),list(E),list(D),list(o),mi.value,al,ah
if __name__=='__main__':
    sec=float(sys.argv[1]); W_=.2; jobs=[]
    for b_ in (4,5):
        for s in spots(b_):
            if s[5]>140 and (b_==4 and s[0]>.53 or b_==5 and s[0]<.5):
                h=math.atan2(s[3][0]-s[4][0],s[3][2]-s[4][2]); z=azs(b_,s[0]); c=[z[k][0] if k in z else h for k in (1,2,3)]
                for kk in range(1,8):
                    k=tuple(kk>>i&1 for i in range(3)); beh=[i for i in range(3) if k[i]]
                    if not any(abs(wr(c[i]-h))<.7 for i in beh): continue
                    if any(abs(wr(c[i]-h))>=.7 for i in beh): continue
                    jobs+=[(b_,s,k,[x-W_ for x in c],[x+W_ for x in c],q,sec) for q in range(3)]
    print(len(jobs),flush=True)
    with mp.Pool(4) as p: r=p.map(job2,jobs,1)
    B={}
    for x in r:
        k=(x[1],round(x[2][0],4),x[2][1],x[3])
        if k not in B or x[0]>B[k][0]: B[k]=x
    L=sorted(B.values(),key=lambda a:-a[0]); pickle.dump(L,open('b3.p','wb'))
    for x in L[:45]: v=x[4]; print(round(x[0]),x[1],'m%.4f j%d lv%d J%.0f'%(x[2][0],x[2][1],x[2][2],x[2][5]),'chase',x[3],'lat%.2f phi%.2f az %s d %s view %.2f %.2f'%(v[0],v[1],[round(a,2) for a in v[14:17]],[round(a) for a in v[17:20]],v[6],v[7]),'clr',x[7][3::5],x[8])
