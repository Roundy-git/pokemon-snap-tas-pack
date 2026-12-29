from take import *
st_,f=sys.argv[1:3]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); L,zs=lst(w,d['acts'],d['S']); g=G('dv'); g.load(st_); z=cpw(w); i=0; PR=[]; T0=g.T()
TH=[k for k,u in enumerate(L) if u[0]&0xC000]; seedl=[]
while i<len(L):
    n=g.step(bn(L[i][0]),L[i][1],L[i][2])
    for _ in range(n): 
        wstep(z,*L[i]); PR.append({z.id[k]:list(z.it[k].pos)+[z.it[k].state] for k in range(8)})
    j=i; i+=n; of=OFFW[g.z.blk]
    k=[t for t in TH if t<i<=t+8]
    if k:
        for t in g.items():
            if t['st']!=1: continue
            p=(t['p'][0]-of[0],t['p'][1],t['p'][2]-of[1]); b=min((math.dist(p,PR[-1-a][id_][:3]),a) for a in range(min(4,len(PR))) for id_ in PR[-1-a])
            nx=cpw(z); wstep(nx,0,0,0); b2=min(math.dist(p,nx.it[q].pos[:]) for q in range(8)); print('throw',k[-1],'step',i,'n',n,'T',g.T()-T0,'match: ago %d d %.2f'%(b[1],b[0]),'next d %.2f'%b2)
g.e.close()
