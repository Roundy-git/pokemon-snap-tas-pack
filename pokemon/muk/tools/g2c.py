from p5 import *
c=C3('g2t'+sys.argv[1],{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('v3e.p','rb'))); w=c.w[2]
for z in (): print(z,[round(F2(x,z)) for x in range(740,900,20)],'x740..880')
def tree(st,T0,Tm,name):
    # nodes: (time idle ends, pose, path). walk options at decision; idle 60
    L=[(T0,st,'')]; best={}; seen=set()
    while L:
        T,ps,path=L.pop()
        if T>Tm: continue
        for ch in range(3):
            for n in range(20,301,20):
                k,v=w.walk(ps,ch,n)
                f=F2(float(v[0]),float(v[1])); key=((T+n)//40*40)
                if key not in best or f>best[key][0]+.5: best[key]=(f,round(float(v[0])),round(float(v[1])),path+str(ch)+'@%d'%T,n)
                if k<n: break
            k,v=w.walk(ps,ch,300); v=tuple(map(float,v)); T2=T+k+(60 if k<300 else 0); s=(T2//15,round(v[0]/6),round(v[1]/6),round(v[2]*4))
            if s in seen: continue
            seen.add(s); L.append((T2,v,path+str(ch)+'@%d '%T))
        s=((T+60)//15,round(ps[0]/6),round(ps[1]/6),round(ps[2]*4))
        if s not in seen: seen.add(s); L.append((T+60,ps,path+'i '))
    print(name,len(seen)); 
    for k in [k for k in sorted(best) if 21960<=k<=22040 or 22200<=k<=22280]: print('  ',k,[round(best[k][0])]+list(best[k][1:]))

for f in sys.argv[1:]:
    c.load(pickle.load(open(f+'.p','rb'))); p=P5(c); t,q=p.cur(2); print(f,'T',c.T(),'p%.4f'%c.p(),'G2 now',[round(v,2) for v in c.pose(2)],'next',t,[round(v,2) for v in q])
    tree(tuple(q),t,22330,f)
c.e.close()
