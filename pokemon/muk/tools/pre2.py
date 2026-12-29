from p5 import *
c=C3('pre',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.pair=True
g=pickle.loads(pickle.load(open('g3.p','rb'))); y=pickle.load(open('y3.p','rb')); c.load(y); n=len(c.inp); suf=g[1][n:]; print(n,len(suf),g[1][:n]==c.inp)
c.pair=False; tg=0; bad=0; sn0=c.sn
for u in suf:
    k=len(c.inp)-n; L=[u[0] for u in suf]
    if len(suf)-90+55<k and ('C_' in L[k]) and 'C_' not in L[k-1] or k==len(suf)-22: S=c.save('q%d'%tg); pickle.dump(S,open('preq%d.p'%tg,'wb')); print(tg,k,c.T(),'%.4f'%c.p(),[round(v,2) for v in view(c.e)[1:]],L[k-3:k+2]); tg+=1
    b,x,yy=u; c.step(b,x,yy,raw=True)
    if 0: tg.pop(0); S=c.save('t%d'%len(tg)); pickle.dump(S,open('pre%d.p'%len(tg),'wb')); print(c.T(),'%.4f'%c.p(),[round(v,2) for v in view(c.e)[1:]],[u[0] for u in suf[len(c.inp)-n-3:len(c.inp)-n+3]])
print(info(c)); print([(i,s[0]) for i,s in enumerate(suf[-90:]) if s[0]])
c.e.close()
