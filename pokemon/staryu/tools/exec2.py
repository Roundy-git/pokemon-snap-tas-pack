from live import *
from bot import *
import final3
def run(src,pl,out,view=None,secs=110,adt=1,start=None,verbose=1,tail=6,shots=False):
    """src: state name, pl: plan tuple. returns dict of what happened. start=(state,i0,loglist) resumes"""
    n,iv,L2=pl[4],pl[5],pl[6]; tv=view or (pl[8],pl[9]); e=Biz('x1'+out,secs=secs); e.step(); I=[]; RY=[]
    def go(b,x=0,y=0): e.step(b,x,y); I.append((b,x,y))
    if start is None:
        e.load('/srv/bz/w/%s.State'%src); [go('Z') for _ in range(3)]; i0=0
    else: e.load(start[0]); i0=start[1]; I+=start[2]
    lat=e.rf(M+4); ph=0 if start is None else 3; last=-99; done={}; box=[None]; tl=0; ev={}; midsave=None
    if start: c0=st(e)
    P0=e.rd(0x800B0598,0x3a0*16); rec=None
    i=i0-1; lagged=False
    while i<n+tail-1:
        i+=1
        c=st(e); P={q['beh']:q for q in pokes(e,(120,))}; m=c['blk']+c['p']; r='R' if any(a<=i<b for a,b in iv) else ''; b='Z '+r; x=y=0
        def track(beh):
            q=P[beh]; yw,p,d=ang(c,mid(q)); yp=box[0]; box[0]=yw; yl=yw if yp is None or abs(wr(yw-yp))>.05 else yw+2*wr(yw-yp)
            sx,sy=stick(c,yl,p); return sx,sy,abs(wr(yw-c['yaw']))<.02+30/d and abs(p-c['pit'])<.02+30/d,abs(math.cos(wr(q['yaw']-c['yaw'])))>.5
        if ph==0:
            if i==0: b+=' C_Up'
            if i>=33: ph=1
        if ph==1:
            x,y,nr,fc=track(2)
            if P[2]['pf']&3==0: ph=2; ev[2]=i; last=-99
            elif i>=L2 and nr and fc and i-last>6 and P[2]['pf']&3: b+=' A'; last=i
        if ph==2:
            x,y,nr,fc=track(1)
            if P[1]['pf']&3==0: ph=3; ev[1]=i; tl=0
            elif m>=4.968 and i>=pl[15].get(1,0) and nr and fc and i-last>6: b+=' A'; last=i
        if ph==3:
            if start is None and midsave is None: midsave=('/srv/bz/w/M_%s.State'%out,i,list(I)); e.save(midsave[0])
            tl+=1; ty,tp=tv; dy=wr(ty-c['yaw'])
            if tl==1: ph3dir='C_Right' if wr(ty-c['yaw'])<0 else 'C_Left'
            # camera turns: C buttons while far away, stick near
            if abs(dy)>1.7 and tl%17==1: b+=' '+ph3dir
            elif abs(dy)<=1.7 or tl>40:
                x,y=stick(c,ty,tp)
            RY.append((i,c['yaw'],c['pit']))
        if i==n+adt: b+=' A'
        o0=e.w(M); go(b.strip(),x,y)
        if e.w(M)==o0: print(out,'lag at',i,'T',c['T']); i-=1; continue
        if i==n-1:
            c=st(e); Pn=pokes(e,(120,)); rec=dict(c=c,P=Pn,phi=e.rf(0x802D2828),hit=None,ev=ev)
            if verbose: print(out,'step n: T',c['T'],'m%.6f'%(c['blk']+c['p']),'plan',round(pl[13][0]),round(pl[13][2]),'eye',[round(v) for v in c['eye']],'view %.3f %.3f'%(c['yaw']%6.2832,c['pit']),'want %.3f %.3f'%(tv[0]%6.2832,tv[1]),'phi%.2f'%rec['phi'],ev); 
            if verbose:
                for q in Pn: print('   ',q['beh'],[round(q[k]) for k in 'xyz'],'yaw %.2f t%.1f'%(q['yaw']%6.2832,q['at']),hex(q['anim']),hex(q['pf']),'plan',[round(v,2) for v in pl[14][q['beh']-1][:6]])
    for _ in range(8): go('Z')
    P1=e.rd(0x800B0598,0x3a0*16); ch=[P1[j*0x3a0:(j+1)*0x3a0] for j in range(16) if P1[j*0x3a0:(j+1)*0x3a0]!=P0[j*0x3a0:(j+1)*0x3a0]]
    if shots: e.shot('/tmp/x_%s.png'%out)
    e.close(); res=dict(rec=rec,photo=ch[-1] if ch else None,I=I,mid=midsave,RY=RY,ev=ev); pickle.dump(res,open('X_%s.p'%out,'wb')); 
    if ch: print(out,'photos',len(ch),'eye in record',[round(v,1) for v in struct.unpack('>6f',ch[-1][8:32])])
    return res
if __name__=='__main__':
    src,G,k,out=sys.argv[1:5]; g=pickle.load(open(G,'rb'))[int(k)]; print('plan %.0f'%g[0],g[4:8]); run(src,g,out,adt=int(sys.argv[5]) if len(sys.argv)>5 else 1)
