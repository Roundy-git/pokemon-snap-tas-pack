from p5 import *
c=C3('tq',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True; S=pickle.load(open('y3.p','rb')); 
def run(seq):
    c.load(S); T0=c.T(); out=[]
    for r in seq:
        d=c.e.w(0x80382BFC); b='C_Right' if d==0 else 'C_Left'; q=c.p(); t=c.T()
        for i in range(30):
            c.step((b+(' R' if r else '')) if c.T()-t<2 else '',raw=True)
            if c.T()-t>=16: break
        out.append('%d:%.1f'%(r,(c.p()-q)*1e4))
    print(' '.join(out),'T',c.T()-T0,'p%.4f'%c.p(),flush=True)
run([0]*14); run([1]*14); run([0,0,0,0,1,0,0,0,0,0,1,0,0,0]); run([0,0,0,0,1,1,0,0,0,0,1,1,1,0,0,0])
c.e.close()
