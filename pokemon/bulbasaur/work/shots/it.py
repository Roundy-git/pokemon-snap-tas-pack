from shot import *
tag,i,pat,Tz,Tp,dy,dp=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])
g=P('it'+i); y,p=dy,dp; t0=time.time(); PRE=eval(sys.argv[9]) if len(sys.argv)>9 else (0,0,0); best=0; cap=float(sys.argv[8]) if len(sys.argv)>8 else 64
while time.time()-t0<88:
    b,er,q,Ts,k=shoot(g,tag,pat,Tz,y,p,Tp,'/tmp/it_%s.png'%i,cap,PRE); s=oracle.prun([b],n=1)[0]['score']; _,vy,vp=rec_view(b); t=tune(b,w=.02,rounds=2)
    print(tag,Ts,Tp,'q%.4f l%.3f'%tuple(q),'tgt %.4f %.4f got %.4f %.4f'%(y,p,vy,vp),s,'tuned',t[0],np.round(t[1],4),flush=True)
    if s>best: best=s; pickle.dump(((pat,Tz,y,p),Tp,g.inp,b,t,cap,PRE),open('it_%s.p'%i,'wb'))
    dy,dp=t[1]; y+=.8*wr(dy-vy); p+=.8*(dp-vp)
print('BEST',best); g.e.close()
