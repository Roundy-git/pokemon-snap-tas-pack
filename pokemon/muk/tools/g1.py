from p5 import *
c=C3('g1t',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('v3e.p','rb'))); 
def show(b,F,st,T0,T1):
    w=c.w[b]; print('walker',b,[round(v,2) for v in st],T0)
    def rec(T,ps,path,d):
        if T>=T1 or d>4: return
        for ch in range(3):
            n=min(300,T1-T); k,v=w.walk(ps,ch,n); v=tuple(map(float,v))
            print('  '*d,path+str(ch),'from',T,'len',k,'at',[round(q,1) for q in v],'F %.0f'%F(v[0],v[1]))
            if d<2: rec(T+k+(60 if k<300 else 0),v,path+str(ch)+' ',d+1)
    rec(T0,st,'',0)
show(1,F1,(764.65,-359.38,5.068),21364,21772); show(2,F2,(855.3,1459.3,4.902),21352,21772); c.e.close()
