from p6 import *
c=C3('vx',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; p=P5(c,W=50,H=6); i=0
for s in ('zA',):
    c.load(pickle.load(open(s+'.p','rb'))); print(s,info(c),'dir',c.e.w(0x80382BFC),[round(v,3) for v in wview(c)[1:]],flush=True)
    if s=='zA':
        S=c.save('b'); c.sn=(c.sn+15)//16*16
        for a in (0,1,2,3,4,5,6,7):
            c.load(S); c.pend=0; tight_turn(p,a); i+=1; A=c.save('t%d'%a); 
            pickle.dump(A,open('zu%d.p'%a,'wb')); print('  a',a,info(c),'dir',c.e.w(0x80382BFC),[round(v,3) for v in wview(c)[1:]],flush=True)
            while c.T()<16722: c.step('Z',raw=True)
            print('     later',info(c),c.st[3],flush=True)
c.e.close()
