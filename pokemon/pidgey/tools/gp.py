import pickle,random
from multiprocessing import Pool
from sim import *
o,s=pickle.load(open('/tmp/w/gust0.p','rb')); a,b=s['ph'],s['ph2']
B=next(b[i*0x3a0:(i+1)*0x3a0] for i in range(14) if b[i*0x3a0:(i+1)*0x3a0]!=a[i*0x3a0:(i+1)*0x3a0] and b[i*0x3a0+0x20:i*0x3a0+0x24]==bytes.fromhex('00804701'))
d=pickle.load(open('/tmp/w/gr_g1.st.p','rb')); F=[r for r in d if 700<=r[0]<=990]; rail=[r[3][0] for r in F]
K={'1':'0x80252590'}; objs=sorted({p['obj'] for r in F for p in r[4] if p['id']==16 and p['beh']==1},reverse=True)
tr={}
for k,ob in zip((1,2),objs):
    q=[]
    for i,r in enumerate(F):
        for p in r[4]:
            if p['obj']==ob: q.append((p['P'],p['t'],p['hdr']))
    tr[k]=q
def yaw(q,i):
    j=min(i,len(q)-2)
    while j>0 and math.dist(q[j][0],q[j+1][0])<.5: j-=1
    A,C=q[j][0],q[j+1][0]; return math.atan2(C[0]-A[0],C[2]-A[2])%(2*math.pi)
def mk(E,ya,pi,pk):
    dr=(20*math.cos(pi)*math.sin(ya),20*math.sin(pi),20*math.cos(pi)*math.cos(ya)); p=setf(B,8,*E,*[E[i]+dr[i] for i in range(3)])
    for i,(P,Y,an,w) in enumerate(pk): p=p[:0x20+24*i]+struct.pack('>I',w)+p[0x24+24*i:]; p=setpk(p,i,*P,Y,an)
    for i in range(len(pk),4): p=p[:0x20+24*i]+bytes(4)+p[0x24+24*i:]
    return p
def job(m):
    mode,seed=m; random.seed(seed); out=[]; t0=time.time(); f=1 if mode in 'AC' else 2; g=3-f
    gi=[i for i,x in enumerate(tr[g]) if hex(x[2])[-3:]=='fe8' or (hex(x[2])[-3:]=='ffc' and math.dist(x[0],tr[g][[k for k,y in enumerate(tr[g]) if hex(y[2])[-3:]=='fe8'][0]][0])<3)]; fi=[i for i,x in enumerate(tr[f]) if hex(x[2])[-3:]==('fe8' if mode in 'CD' else 'fd4')]
    best=[]
    while time.time()-t0<50:
        L=[];Q=[]
        while len(L)<40:
            if best and random.random()<.7:
                _,q=random.choice(best[:12]); ci,i,j,oy,op=q; ci+=random.randint(-6,6); i+=random.randint(-6,6); j+=random.randint(-5,5); oy+=random.gauss(0,.05); op+=random.gauss(0,.05)
                if not(0<=ci<len(rail) and i in fi and j in gi): continue
            else: ci=random.randrange(len(rail)); i=random.choice(fi); j=random.choice(gi); oy=random.gauss(0,.15); op=random.gauss(0,.12)
            E=rail[ci]; P,an,_=tr[f][i]; D=math.dist(E,P)
            if not 70<D<(480 if mode in 'CD' else 300): continue
            G,ga,_=tr[g][j]; dx,dy,dz=P[0]-E[0],P[1]+25-E[1],P[2]-E[2]
            w=0x804701 if mode in 'CD' else 0x802700
            L.append(mk(E,math.atan2(dx,dz)+oy,math.atan2(dy,math.hypot(dx,dz))+op,[(P,yaw(tr[f],i),an,w),(G,yaw(tr[g],j),ga,0x804701 if hex(tr[g][j][2])[-3:]=='fe8' else 0x806700)])); Q.append((ci,i,j,oy,op))
        for r,q in zip(prun(L),Q): best.append((r['score'],q)); 
        best.sort(key=lambda x:-x[0]); best=best[:60]; best=[b for k,b in enumerate(best) if all(b[1]!=c[1] for c in best[:k])]; out.append(0)
    v=best[0][1]; pickle.dump((mode,best,None),open('gp_%s%d.p'%(mode,seed),'wb')); return mode,len(out)*40,v,[x[0] for x in best[:6]],[round(x) for x in rail[v[0]]],[round(x) for x in tr[f][v[1]][0]],round(math.dist(rail[v[0]],tr[f][v[1]][0]))
if __name__=='__main__':
    print({k:len(v) for k,v in tr.items()},B[:8].hex())
    with Pool(4) as p:
        for r in p.imap_unordered(job,[('B',11),('B',12),('B',13),('A',14)]): print(r,flush=True)
