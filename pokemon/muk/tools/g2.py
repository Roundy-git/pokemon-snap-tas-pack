from p5 import *
c=C3('g2t',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('v3e.p','rb'))); w=c.w[2]
print('F2 map'); 
for z in range(1280,1500,20): print(z,[round(F2(x,z)) for x in range(740,900,20)],'x740..880')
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
    for k in sorted(best): print('  ',k,[round(best[k][0])]+list(best[k][1:]))
tree((855.3,1459.3,4.902),21412,22080,'from 21412'); tree((857.25,1408.63,4.2),21670,22080,'from 21670'); tree((828.7,1468.8,5.21),21770,22300,'from 21770')
c.e.close()
