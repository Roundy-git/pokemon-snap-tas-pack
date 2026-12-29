from cart import *; from recp import *; import sys,collections
u=lambda b,f,o:struct.unpack('>'+f,b[o:o+struct.calcsize(f)])
def sphs(r):
    o=[]
    for m in r['mons']:
        q=m[12+0x3c:]; 
        if u(q,'i',0x10)[0] and u(q,'f',0x58)[0]>0: o.append(u(q,'3f',0x60)+u(q,'f',0x58))
    return o
def test(n):
    co=Course(open(f'/srv/bz/w/rec_{n}/o.start.ram','rb').read()); live={}; cnt=collections.Counter(); miss=[]; mx=0; pr=None; ends=[]; full=[]
    for f,d in frames(n):
        r=parse(d); S=[sphs(r)]+([sphs(pr)] if pr else [])
        ids=set()
        for k,p,q in r['items']:
            ids.add(k); st=q[1]; v=u(q,'3f',8); 
            if k not in live or live[k]['kind']!=q[0] or live[k]['t'].state==0 and st==1:
                t=It(); t.pos[:]=p; t.vel[:]=v; t.prev[:]=u(q,'3f',0x20); t.kind=q[0]; t.state=st; live[k]=dict(kind=q[0],t=t,f0=f,ok=0,bad=0,ev=[]); cnt['items']+=1; full.append(live[k])
                continue
            L0=live[k]; t=L0['t']
            if t.state!=1: 
                if st==1 : cnt['still but flying']+=1; miss.append((f,k,'state',t.state,st,L0['ev'][-3:])); 
                if st!=t.state: pass
                t.state=st; t.pos[:]=p; t.vel[:]=v; continue
            if pr and r['blk']==pr['blk']+1: L.itshift(co.c,pr['blk'],C.byref(t))
            best=None
            for s in S:
                z=cpy(t); ev=[]
                for m in range(7):
                    e=max(abs(z.pos[j]-p[j]) for j in range(3)); 
                    if best is None or e<best[0]: best=(e,cpy(z),list(ev),m)
                    ev.append(co.itstep(r['blk'],z,s))
                if best[0]<.05: break
            e,z,ev,m=best
            if e<.05:
                L0['t']=z; cnt['steps']+=m; L0['ok']+=m; mx=max(mx,e); 
                for x in ev:
                    if x: cnt['contact%d'%min(x,4)]+=1; L0['ev'].append((f,x))
                if (z.state!=1)!=(st!=1): cnt['state differs']+=1; miss.append((f,k,'st',z.state,st)); z.state=st
            else:
                cnt['miss']+=1; L0['bad']+=1; miss.append((f,k,'%x'%q[0],'err',round(e,2),'pos',[round(x,1) for x in p],'vel',[round(x,1) for x in v],'ev',ev,'st',st,'hit',z.hit)); t.pos[:]=p;t.vel[:]=v;t.prev[:]=u(q,'3f',0x20);t.state=st
        for k in list(live):
            if k not in ids: del live[k]
        pr=r
    print('==',n,dict(cnt),'max',round(mx,5),'flawless flights',sum(1 for x in full if not x['bad']),'/',len(full))
    for m in miss[:5]: print('   ',m)
for n in sys.argv[1:]: test(n)
