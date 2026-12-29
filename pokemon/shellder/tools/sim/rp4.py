# photo search over planned rides (hits and jump times from the plan) x start delay. rp2.py tag secs n files
src=open('sp.py').read().split("if __name__=='__main__'")[0]
import sys,os,glob;B_=sys.argv; os.environ['QR']='(0,0,0)'; exec(src)
from scipy.spatial import cKDTree
TM=int(os.environ.get('TM','17')); HO=float(os.environ.get('HO','2')); H1=float(os.environ.get('H1','1')); PLN=[]
for f in B_[4:]:
    for c,p,r in pickle.load(open(f,'rb')):
        d2=r['L'][0]-r['L'][1]
        if r['m1']>.02 or r['m2']>.02 or not 45<=d2<=49 or c>float(os.environ.get('CM','8')): continue
        PLN.append((p,r))
u={}; [u.setdefault((round(r['rows'][3][4],4),r['rows'][3][5]>.004,*[a-r['L'][0] for a in r['L']],r['s1'],r['s2']),(p,r)) for p,r in PLN]; PLN=list(u.values())
NS=int(os.environ.get('NS','90')); rg=np.random.default_rng(int(os.environ.get('SEED','5'))+77); DD=eval(os.environ.get('DL','list(range(-98,142,3))')); A=[];BA=[];ID=[];HBL=[]
for j,(p,r) in enumerate(PLN):
    n0=r['n']-len(r['rows'])
    for m,w in enumerate(r['rows']):
        k=list(w[:4]); st=r['L'][0]+k[0]; hb=[]
        for i in range(4):
            q_=PP[i][k[i]] if 0<=k[i]<len(PP[i]) else (0,-500,0); h=0
            if i==2: h=k[2]-r['s1']+HO
            if i==0: h=max(0,k[2]-r['s2']+H1)
            hb+=[q_[0],q_[1],q_[2],math.radians(2*k[i]+6*min(60,h))]
        if not 139<=k[0]<=144 or st%2 or st-r['L'][2]-r['p'][8]<TM: continue
        for d in range(NS):
            dn=int(rg.integers(0,4)); bo=int(rg.integers(0,60))*4; de=int(rg.integers(0,33))*4+2; an=(63+st+de)%79; hb2=list(hb); hb2[11]=hb[11]-math.radians(6*dn); y_=100+15*math.sin(bo*2*pi/240)
            if y_>106: bo=int(rg.integers(35,57))*4
            A.append([k[0],k[1],k[2],k[3],w[4],w[5]]); BA.append([100+15*math.sin(bo*2*pi/240),an]); ID.append((j,m,(int(bo),int(an),int(de),dn))); HBL.append(hb2)
PA=np.array(A,'f8'); BAA=np.array(BA,'f8'); C.setba.argtypes=[dp]; C.setba(P(BAA)); W=np.c_[PA*[1,1,1,.05,700,60],BAA*[.15,.1]]; d_,nb=cKDTree(W).query(W,k=25,workers=4); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24)
HBA=np.array(HBL,'f8'); C.sethb.argtypes=[dp]; C.sethb(P(HBA))
if __name__=='__main__':
    tag,secs,n=B_[1],float(B_[2]),int(B_[3]); T=pickle.load(open('R_fp.p','rb'))[:3]; J=[]; rng=np.random.default_rng(int(os.environ.get('SEED','5'))); good=np.where((np.abs(PA[:,0]-141)<2))[0]; print('plans',len(PLN),'rows',len(PA))
    for i in range(n): v=T[i%3][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+int(os.environ.get('SEED','5')),secs,(int(rng.choice(good)),v),150.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); print([round(r[1]) for r in R],flush=True); Q=[]
    for r in R[:4]: v=r[2].copy(); v[9]=BAA[r[3]][1]; Q.append((r[0],r[1],v,r[3]))
    show(Q); out=[]
    for r in R:
        j,m,d=ID[r[3]]; out.append((r[1],PLN[j],m,d,r[2]))
    for s,(p,r),m,d,v in out[:6]: print(round(s),[round(z,3) for z in p],'L',r['L'],'row',r['rows'][m][:4],'q %.4f'%r['rows'][m][4],'d',d,'hits h3 %d h1 %d'%(r['rows'][m][2]-r['s1']+HO,r['rows'][m][2]-r['s2']+H1),'yaw %.3f pit %.3f'%(v[6]%6.283,v[7]))
    pickle.dump(out,open('RP2_%s.p'%tag,'wb'))
