from ds import *; from sr import steps
n,f,k,tag,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
rows=pickle.load(open('cmp_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
r=pickle.load(open(f,'rb')); r=r[k] if isinstance(r,list) else r; L,_=steps(w,r[1],r[2],r[3]); z=cpw(w); S={}
for i,u in enumerate(L): wstep(z,*u); S[i+1]=cpw(z)
for t,l,q,i_ in rows:
    i=t-w.c.t
    if a<=i<=b:
        z=S[i]; of=OFFW[z.c.blk]; print(i,l,'G',q,'S',[(round(v.x+of[0]-500,1),round(v.z+of[1]-4000,1),v.an,round(v.at,1)) for v in z.v],[(q_[0],q_[1],q_[2][0]-500,q_[2][1],q_[2][2]-4000) for q_ in i_ if 1][-3:],[(round(t_.pos[0]+of[0]-500),round(t_.pos[2]+of[1]-4000),t_.state) for t_ in z.it if t_.state])
