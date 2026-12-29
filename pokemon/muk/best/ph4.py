from sh4 import *
src,dst,yaw,pit,d,every,Tm=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]); t=time.time()
c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open(src+'.p','rb'))); print('start',info(c),[round(v,2) for v in view(c.e)[1:]])
for i in range(d): c.step(raw=True)
x=y=0; out={}; k=0; done=False
while c.T()<Tm and time.time()-t<100:
    x,y,X,Y=aimzoom(c,yaw,pit,0,x,y); c.step('Z',X,Y,raw=True); k+=1; E,yw,pt=wview(c); err=max(abs(yw-yaw),abs(pt-pit)*1.3)
    if err<.05 and not done: done=True; print('aimed',k,c.T(),'p%.4f'%c.p(),round(yw,3),round(pt,3),flush=True)
    if err<.3 and k>8 and k%every==0:
        S=c.save('pp'); p0=getp(c.e); c.step('Z A',raw=True); c.step('Z A',raw=True)
        for _ in range(12): c.step('Z',raw=True)
        q=getp(c.e); ch=[i for i in range(8) if q[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]; c.load(S)
        if ch: out[(c.T(),round(c.p(),4))]=q[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]
print('photos',len(out),info(c),[e for e in c.ev if e[1]==3][-4:],'%.0fs'%(time.time()-t)); pickle.dump(out,open(dst+'.ph','wb')); c.e.close()
