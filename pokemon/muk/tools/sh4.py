from p5 import *; import struct
PH=0x800B0598; N=8*0x3a0
def getp(e): return e.rd(PH,N)
def info4(p):
    q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; return [round(v) for v in q[:3]],round(math.atan2(d[0],d[2]),4),round(math.asin(max(-1,min(1,d[1]/20))),4),[(struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19,)+tuple(round(v,2) for v in struct.unpack('>5f',p[0x24+24*i:0x38+24*i])) for i in range(4)]
def aimzoom(c,yaw,pit,n,x,y):
    """one zoomed step towards the wanted view"""
    E,yw,pt=wview(c); w=lambda a:(a+math.pi)%(2*math.pi)-math.pi; ex=-w(yaw-yw)/.0003125/6; ey=(pit-pt)/.0001875/6
    x+=max(-12,min(12,max(-66,min(66,ex))-x)); y+=max(-12,min(12,max(-66,min(66,ey))-y)); X,Y=int(round(x)),int(round(y)); return x,y,(X if abs(X)>=7 else 0),(Y if abs(Y)>=7 else 0)
if __name__=='__main__':
    src,dst,d,yaw,pit=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); t=time.time()
    c=C3(dst,{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); p=P5(c)
    print('start',c.T(),'p%.4f'%c.p(),[round(v,2) for v in view(c.e)[1:]])
    for i in range(d): c.step(raw=True)
    n0=len(c.ev); m=int(sys.argv[6]) if len(sys.argv)>6 else 0; x0=0
    for j in range(m):   # turns with the stick held on the last one: the reticle travels while the cart stands still
        b='C_Right' if c.e.w(0x80382BFC)==0 else 'C_Left'; x0=0; want=c.e.w(0x80382BFC)
        for i in range(22):
            if j==m-1: x0+=max(-12,min(12,(-78 if b=='C_Right' else 78)-x0)); 
            c.step(b if i<2 else '',int(x0),0,raw=True)
            if i>8 and abs(view(c.e)[1]-(1.98 if b=='C_Right' else -2.78))<.06: break
        print('turn',b,i,c.T(),'p%.4f'%c.p(),round(view(c.e)[1],2))
    r=shoot(c,p,3,x0=x0); 
    if not r: sys.exit()
    x=y=0; print('hit due',r,'T',c.T(),'view',[round(v,3) for v in wview(c)[1:]])
    out={}; k=0; hit=None
    while c.T()<r+40 and time.time()-t<100:
        x,y,X,Y=aimzoom(c,yaw,pit,0,x,y); c.step('Z',X,Y,raw=True); k+=1
        h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]
        if h and not hit: hit=h[0][0]; print('HIT',hit,'p%.4f'%c.p(),info(c),'view',[round(v,3) for v in wview(c)[1:]],flush=True)
        if hit and (c.T()-hit)%3==0:
            S=c.save('pp'); p0=getp(c.e); c.step('Z A',raw=True); c.step('Z A',raw=True)
            for _ in range(12): c.step('Z',raw=True)
            q=getp(c.e); ch=[i for i in range(8) if q[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]; c.load(S)
            if ch: out[c.T()]=q[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]; 
            if len(out)==1 and ch: print(info4(out[c.T()]))
    print('photos',len(out),'end',info(c),'view',[round(v,3) for v in wview(c)[1:]],'%.0fs'%(time.time()-t)); pickle.dump(out,open(dst+'.ph','wb')); c.e.close()
