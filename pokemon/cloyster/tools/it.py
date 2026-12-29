from fs import *
import time
w=int(sys.argv[1]); J=eval(sys.argv[2])[w::3]; N=sys.argv[3]; lim=float(sys.argv[4]); TG=sys.argv[5]; g=G('w%d'%w,115); t0=time.time(); best=0; c=0
wt=time.time
def robust(al):
    top=[a for a in al[:60]]; r=[]
    for a in top[:15]:
        nb=[b[0] for b in al if abs(b[1]-a[1])<.0012 and abs(b[2]-a[2])<.0012]; r.append((np.mean(nb)+min(len(nb),4),a))
    return max(r)[1]
for (n,ty,tp,zi,P,y1,p1,ST) in J:
    y,p=y1,p1
    for k in range(3):
        if time.time()-t0>lim: break
        r=shoot(g,N,n,ty,tp,zi,P,y,p,ST); b0=r['b']; import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): O=show((n,P),r)
        _,vy,vp=rec_view(r['b']); al=fsearch(r['b'],n=90,w=.009 if k==0 else .004,rounds=2,nj=1,c=None if k==0 else tgt); 
        if k==0 or al[0][0]>topv: tgt=robust(al)[1:3]; topv=al[0][0]
        print(n,P,'k3',r['k3'],'aim %.4f %.4f view %.4f %.4f'%(y,p,vy,vp),'SCORE',O['score'],O['same'],O['clr'][:3],'| best near',al[0][:3],'target',tgt,flush=True)
        c+=1; pickle.dump(((n,ty,tp,zi,P,y,p,ST),r,O,N),open('shots/%s%d_%d.p'%(TG,w,c),'wb'))
        y+=tgt[0]-vy; p+=tgt[1]-vp
g.e.close()
