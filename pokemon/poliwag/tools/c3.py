from lib import *
k=int(sys.argv[1]);e=open_('c3%d'%k)
def adv(s,s2):
    n=0
    while s!=s2 and n<3000: s=(s*214013+2531011)&0xffffffff; n+=1
    return n
def r16(s): return s>>16
# schedule: R from step T>=1331+k*4; throw at 1352 w/ y stick
e.load(W+'R1.State'); s0=s=e.w(0x80040F40); tot=0; rec=[]; t0=time.time()
prev={}; hits=[]
for i in range(215):
    t=T(e); R='R' if i>=k*5 else ''
    a=(R,0,0)
    if t>=1352 and k<9 and 1352<=t<1353: a=((R+' B').strip(),0,0)
    e.step(*a); s2=e.w(0x80040F40); n=adv(s,s2); 
    m=mons(e); 
    for b,q in m.items():
        y=q['yaw']
        if b not in prev or abs(prev[b]-y)>.01:
            d=y/math.pi*180; x=s; hit=[]
            for j in range(1,n+1):
                x=(x*214013+2531011)&0xffffffff
                if abs(((x>>16)*360//65536)-round(d%360))<=0: hit.append(j)
            print(k,'T',T(e),'beh',b,'yaw deg %.1f'%d,'n',n,'hit draws',hit,'anim',AN.get(q['anim']),round(q['at'],1),flush=True)
        prev[b]=y
    s=s2; tot+=n; rec.append((T(e),n))
    if i%40==0 or i==214: c=cart(e); print(k,'T%d p%.4f lat%.3f'%(c['T'],c['p'],c['lat']),[round(v) for v in c['eye']],[(i_['st'],[round(v) for v in i_['p']]) for i_ in items(e)],round(time.time()-t0,1),flush=True)
print(k,rec)
e.close()
