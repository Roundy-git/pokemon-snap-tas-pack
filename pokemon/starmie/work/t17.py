from t15 import *
if __name__=='__main__':
    w=int(sys.argv[1]); e=Biz('t17_%d'%w,secs=100); e.step()
    if w==3:
        L=lines(); e.load('/srv/bz/w/M8600.State')
        for i in range(8600,8694): e.step(*L[i])
        print('icy',cart(e)['T'],[(k,v['anim'],round(v['at'],1),[round(x,1) for x in v['p']]) for k,v in stars(e).items() if k[0]==121]); e.close(); sys.exit()
    Z=pickle.load(open('t14.p','rb')); b,(P,r,j,gp,sp,k0)=[Z[4],Z[5],Z[6]][w]
    ex=BB[P][0]; base=68+P[0]; J={k:ex[k][4]-base for k in(1,2,3)}
    off=set(range(J[2]-r-1,J[2]-1))|set(range(J[3]-1-j,J[3]-1))|set(range(J[3]+3,2000)); wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    print('loaded',flush=True)
    if J[2]-r-1<P[1]+5: print('R window short',J,r,P)
    e.load('/srv/bz/w/M8000.State'); q=seqof(*P); seq=[]; s0=None
    if 1:
        pass
    for i in range(base+J[3]+12):
        n=i-base; x=q[i] if i<base else ('C_Right' if n==255 else 'R' if n>=P[1] and n not in off else '',0,0); e.step(*x); seq.append(x)
        if n>220:
            c=cart(e); s={k[1]:v for k,v in stars(e).items() if k[0]==121}
            for k in(1,2,3):
                if k in s and s[k]['fl']==0 and (s0 is None or k not in s0): s0=s0 or {}; s0[k]=(n,c['T'],s[k]['yaw'])
    e.save('/srv/bz/w/R%d.State'%w); pickle.dump((seq,b,(P,r,j,gp,sp,k0),J),open('R%d.p'%w,'wb'))
    print(P,r,j,J,s0,'err',[round(float(min(abs(wr(s0[k][2]-sp[k-1][1]-m*sp[k-1][0])) for m in(0,1))),3) for k in s0],'eye',[round(z) for z in c['eye']],c['lat'],'frames',len(seq)); e.close()
