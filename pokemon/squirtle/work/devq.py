from gq import *
b,af=sys.argv[1:3]; w=ldb(open('st/%s.wb'%b,'rb').read()); D=pickle.load(open(af,'rb')); S=D['S'][:D['T']-7]
g=G('D'+b,100); g.load(b); REC=hook(g); ZE,i,note=feed(g,w,S,'D'+b,80); g.e.close(); pickle.dump((REC,[bytes(ZE[0])]*len(ZE),S),open('dv_%s.rec'%b,'wb'))
W_={z.c.t:z for z in ZE}; last={}
for t in sorted(REC):
    if t not in W_ or REC[t][1]>.02: continue
    z=W_[t]; of=OFFW[z.c.blk]
    for i,m in REC[t][2].items():
        v=z.v[i]; dx,dz=m[2][0]-of[0]-v.x,m[2][2]-of[1]-v.z; k=(SN[v.st],m[0],v.an,round(dx,1),round(dz,1))
        if last.get(i)!=k: print(t,NMN[i],k,'at',m[1],v.at,'dy',round((m[3]-v.yaw+math.pi)%(2*math.pi)-math.pi,3),'xz',round(v.x),round(v.z)); last[i]=k
