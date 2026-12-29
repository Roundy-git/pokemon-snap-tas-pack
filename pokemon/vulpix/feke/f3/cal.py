from vs import *
import sys
LOG=pickle.load(open(sys.argv[1],'rb')); mx=int(sys.argv[2]) if len(sys.argv)>2 else 40
def z_(b): q=St(); C.memmove(C.byref(q),b,C.sizeof(q)); return q
O=[m['o'] for m in LOG[0]['mons']]; r=LOG[0]; w,ids=world(z_(r['z']),r['mons'],r['items']); inv={v:k for k,v in ids.items()}; bad=0; ok=0; known=dict(ids); tot=0
prev=r
for r in LOG[1:]:
    z=z_(r['z']); n=z.t-w.c.t
    if n<=0: continue
    H=[cpw(w)]
    for _ in range(n): wstep(w,0,0,0); H.append(cpw(w))
    w.c=z; cur={i['o']:i for i in r['items']}; pc={i['o']:i for i in prev['items']}
    for o,i in cur.items():
        new=o not in known or (o in pc and pc[o]['rest']>i['rest']+20) or known[o] not in [w.id[k] for k in range(8) if w.it[k].state>0]
        if new and i['st']==1:
            k=[k for k in range(8) if w.it[k].state<=0][0]; t=w.it[k]; of=OFFW[z.blk]; w.nthrow+=1; t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; t.prev[:]=t.pos[:]; t.rest=i['rest']; t.kind=i['id']; t.state=1; w.id[k]=w.nthrow; known[o]=w.nthrow
        elif o in known:
            for k in range(8):
                if w.id[k]==known[o] and w.it[k].state>0:
                    t=w.it[k]; of=OFFW[z.blk]; e=max(abs(t.pos[0]+of[0]-i['p'][0]),abs(t.pos[1]-i['p'][1]),abs(t.pos[2]+of[1]-i['p'][2]))
                    if e>.5 or t.state!=i['st']:
                        if e<80 and bad<mx*3 and '-v' in sys.argv: print('T',r['T'],'item',known[o],'off',round(e,2),t.state,i['st'])
                        t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; t.state=i['st']; t.rest=i['rest']
    nx=cpw(w); wstep(nx,0,0,0); H.append(nx)
    for k,o in enumerate(O):
        m=[m for m in r['mons'] if m['o']==o][0]; v=w.v[k]; V=[h.v[k] for h in H[-4:]]; e=min(max(abs(v.x-m['loc'][0]),abs(v.y-m['y']),abs(v.z-m['loc'][2])) for v in V); ye=min(abs((v.yaw-m['yaw']+math.pi)%(2*math.pi)-math.pi) for v in V); ae=min(abs(v.at-m['at']) for v in V); tot+=1; an_=[v.an for v in V]
        rnd=m['tg']==0x2098 and m['an']<3
        if (e>.02 or ye>.002 or ae>.02 or m['an'] not in an_):
            if not rnd and bad<mx: bad+=1; print('T',r['T'],'n',n,'V%d'%k,'sim',SN[v.st],'at %.2f (%.2f %.2f) %.4f'%(v.at,v.x,v.z,v.yaw),'game tg %x'%m['tg'],ANN[m['an']],'at %.2f (%.2f %.2f) %.4f'%(m['at'],m['loc'][0],m['loc'][2],m['yaw']),'d %.2f y %.3f'%(e,ye),flush=True)
            if not rnd: ok-=1
            sv=(v.reached,v.ended,v.turn,v.ex,v.tx,v.ty,v.tz,v.sent); setv(v,m,z.blk,known)
        elif rnd: setv(v,m,z.blk,known)
        ok+=1
    prev=r
print('ok',ok,'of',tot)
