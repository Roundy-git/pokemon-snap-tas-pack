# rs.py tag secs n files : pool of all rows (shoot rides with throws) x delay; HT env
src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; exec(src)
from scipy.spatial import cKDTree
D=eval(os.environ.get('DL','list(range(-120,240,3))')); A=[];BA=[];ID=[]; RS=[pickle.load(open(f,'rb')) for f in B_[4:]]
for j,r in enumerate(RS):
    for m,w in enumerate(r['rows']):
        k=[]
        for i in range(4):
            p=w['P'].get(i+1); kk=w['k'][i]
            if p and 8<kk<len(PP[i])+3: a0=max(0,kk-5); kk=a0+int(np.linalg.norm(PP[i][a0:kk+4]-np.array(p[:3]),axis=1).argmin())
            k.append(kk if kk<len(PP[i])-6 else 300)
        for d in D: A.append([*k,w['q']+float(os.environ.get('QADD','0')),w['l']]); BA.append([100+15*math.sin((w['T']-1082+d)*2*pi/240+pi),(int(w['at'])+d)%79]); ID.append((j,m,d))
PA=np.array(A,'f8'); BAA=np.array(BA,'f8'); C.setba.argtypes=[dp]; C.setba(P(BAA)); W=np.c_[PA*[1,1,1,.05,700,60],BAA*[.15,.1]]; d_,nb=cKDTree(W).query(W,k=25,workers=4); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24)
if __name__=='__main__':
    tag,secs,n=B_[1],float(B_[2]),int(B_[3]); T=pickle.load(open('R_fp.p','rb'))[:3]+pickle.load(open('R_l2.p','rb'))[:3]; J=[]; rng=np.random.default_rng(5); good=np.where((np.abs(PA[:,1]-190)<4)&(np.abs(PA[:,4]-2.222)<.004))[0]; print('rides',len(RS),'rows',len(PA),len(good))
    for i in range(n): v=T[i%6][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+11,secs,(int(rng.choice(good)),v),150.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); print([round(r[1]) for r in R]); Q=[]
    for r in R[:3]: v=r[2].copy(); v[9]=BAA[r[3]][1]; Q.append((r[0],r[1],v,r[3]))
    show(Q); sn=set(); out=[]
    for r in R:
        j,m,d=ID[r[3]]; out.append((r[1],RS[j]['cfg'],RS[j]['rows'][m]['k'],d,r[2],B_[4+j],m))
        if j in sn or len(sn)>9: continue
        sn.add(j); print(round(r[1]),RS[j]['cfg'][0],[round(z,2) for z in RS[j]['cfg'][1:]],'row',m,'k',RS[j]['rows'][m]['k'],PA[r[3]][:4].astype(int).tolist(),'q %.4f l %.3f'%tuple(PA[r[3]][4:]),'d',d,BAA[r[3]].round().astype(int).tolist(),'h',r[2][12:15].astype(int).tolist(),'real hits',RS[j]['rows'][m]['hit'],B_[4+j].split('/')[-1])
    pickle.dump(out,open('RS_%s.p'%tag,'wb'))
