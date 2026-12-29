import sys,struct; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
mode=sys.argv[1]; N=int(sys.argv[2]); e=Biz('g'+mode,secs=170)
e.step(); e.load('/srv/bz/w/v0.st')
def pk(a,v,n=1):
    r=e.ev('memory.write_u%s(0x%x,%d)'%('8' if n==1 else '32_be',a&0x7fffff,v)); e.c={}
if mode!='A':
    pk(0x802D29B4,100)
    for i in(1,2,3): pk(0x802D29B4+8*i,0)
def fish():
    r=[];o=e.w(0x8004A9F4)
    while 0x80000000<=o<0x80800000 and len(r)<40:
        u=e.w(o+0x58); d=e.w(o+0x48); x=e.w(d+0x4c)
        if 0x80000000<=u<0x80800000: r.append((o,struct.unpack('>I',e.rd(u,4))[0],e.w(o+0x50)))
        o=e.w(o+4)
    return r
mx=0;prev=0;sp=0;both=0;known=None;ptr0=0;shots=0;ov=[]
for k in range(N):
    b='' 
    if 20<k: 
        if k%24<3: b='A'
        elif 12<=k%24<15: b='B'
    if mode=='C' and e.w(0x802D2980): pk(0x802D2980,0,4)
    e.step(b,0,25 if 5<k<18 else 0)
    f=fish(); g=[q for q in f if (q[1]>>16)==0x76 or q[1]==0x76]
    if k==0: print([hex(q[1]) for q in f][:14],flush=True)
    vis=[q for q in g if not q[2]&1]
    p=e.w(0x802D2980)
    if p and p!=ptr0: sp+=1
    ptr0=p
    if len(g)>1: both+=1; ov.append((k,len(g),len(vis),[hex(q[2]) for q in g]))
    mx=max(mx,len(g))
    if len(vis)>=(2 if mode=='C' else 1) and shots<12 and k%10==0: e.shot('/srv/bz/w/%s_%d.png'%(mode,k)); shots+=1
print(mode,'frames',N,'item fish spawned',sp,'max goldeen',mx,'frames with 2+',both,ov[:6],ov[-3:],e.rf(0x80366BA4),e.w(0x80366BAC)); e.close()
