# land the exact aim: replay recorded inputs with tiny stick changes. args: tag state-file record-file key yaw pit offsets
from shoot import *; import shoot,random
from oracle import prun
tag,rf,key=sys.argv[1:4]; Y,Pt=float(sys.argv[4]),float(sys.argv[5]); D=json.loads(sys.argv[6]); secs=float(sys.argv[7])
o=[o for o in pickle.load(open(rf,'rb')) if o[0]==key][0]; e=Biz(tag,secs=200); e.step(); t0=time.time(); shoot.S0=o[4]; pre=len(o[3])
L,new,lg=shoot.shoot(e,Y,Pt,178,after=12); base=[list(x) for x in lg]; iA=next(i for i,x in enumerate(base) if 'A' in x[0]); O=[]
def view(p): E=struct.unpack('>6f',p[8:32]); d=[E[3+i]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
def play(q):
    e.load(shoot.S0); p0=e.rd(PH,0x3a0*4)
    for b,x,y in q: e.step(b,x,y)
    p=e.rd(PH,0x3a0*4); n=[p[j*0x3a0:(j+1)*0x3a0] for j in range(4) if p[j*0x3a0:(j+1)*0x3a0]!=p0[j*0x3a0:(j+1)*0x3a0]]; return n[-1]
def spread(q,ax,tot):
    """add tot stick units on axis ax over the frames just before the shutter, where the stick is already off centre"""
    idx=[i for i in range(iA-60,iA-8)]; g=[i for i in idx if abs(q[i][ax])>=9]; tot=int(round(tot)); s=1 if tot>0 else -1
    if len(g)>=12:
        for n in range(abs(tot)): q[g[(n*7)%len(g)]][ax]+=s
    elif tot:   # a gentle push of its own
        if abs(tot)<8: tot2=[8*s*1+tot,-8*s]; 
        else: tot2=None
        c=iA-40
        if tot2: 
            for i in range(1): q[c][ax]+=tot2[0]; q[c+6][ax]+=tot2[1]
        else:
            n=max(1,abs(tot)//9); per=[abs(tot)//n+(1 if j<abs(tot)%n else 0) for j in range(n)]
            for j in range(n): q[c+j][ax]+=s*per[j]
p=new[-1]; y,pt=view(p); print('first',round(y,5),round(pt,5),round(time.time()-t0),'stick near shutter',[(x[1],x[2]) for x in base[iA-60:iA-8:6]])
cur=[list(x) for x in base]
for dy,dp in D:
    if time.time()-t0>secs: break
    q=[list(x) for x in cur]
    for it in range(2):
        spread(q,1,-(Y+dy-y)/.0003125); spread(q,2,(Pt+dp-pt)/.0001875)
        p=play([tuple(x) for x in q]); y,pt=view(p)
        if abs(Y+dy-y)<.0002 and abs(Pt+dp-pt)<.0002: break
    cur=q; O.append((y,pt,[tuple(x) for x in q],p))
e.close()
r=prun([o_[3] for o_ in O]+[new[-1]],n=1)
for o_,a in zip(O,r): print(a['score'],a['same'],a['clr'][:4],round(o_[0],5),round(o_[1],5))
pickle.dump((o[3],O,[a['score'] for a in r]),open(tag+'.fin','wb'))
