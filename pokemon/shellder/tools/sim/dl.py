# dl.py HT-mode file(s) of shoot results: best score vs start delay for the exact ride (positions from the photo record when present)
src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; exec(src)
rs=[pickle.load(open(f,'rb')) for f in B_[1:]]
D=list(range(-120,240,2)); A=[];BA=[];ID=[]
for j,r in enumerate(rs):
    b=r['b']; rec=[struct.unpack('>I5f',b[32+24*i:56+24*i]) for i in range(12)]; rec=[x for x in rec if x[0]>>19==90]; ks=[300]*4
    for x in rec:
        p=np.array([x[2]+O[0],x[3],x[4]+O[2]]); c=[(np.linalg.norm(PP[i]-p,axis=1).min(),i,int(np.linalg.norm(PP[i]-p,axis=1).argmin())) for i in range(4)]; m=min(c); ks[m[1]]=m[2] if m[2]<len(PP[m[1]])-6 else 300
    E=[struct.unpack('>f',b[8+4*i:12+4*i])[0]+O[i] for i in range(3)]; print(j,'k record',ks,'game k',r['k'],'E rec',np.round(E,1),'at',[round(x[1],1) for x in rec],r['q'])
    for d in D: A.append([*ks,r['q'][0],r['q'][1]]); BA.append([100+15*math.sin((r['T']-1082+d)*2*pi/240+pi),(int(r['at'])+d)%79]); ID.append((j,d))
PA=np.array(A,'f8'); BAA=np.array(BA,'f8'); C.setba.argtypes=[dp]; C.setba(P(BAA)); NBR=np.array([[ (i//len(D))*len(D)+(i%len(D)+z)%len(D) for z in (-6,-5,-4,-3,-2,-1,1,2,3,4,5,6)] for i in range(len(PA))],'i4'); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),12)
if __name__=='__main__':
    T=pickle.load(open('R_fp.p','rb'))[:3]+pickle.load(open('R_l2.p','rb'))[:3]; J=[]
    for j in range(len(rs)):
        for i in range(36): v=T[i%6][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+11,float(os.environ.get('SE','3')),(j*len(D)+5*i%len(D),v),60.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); Q=[]
    for r in R[:3]: v=r[2].copy(); v[9]=BAA[r[3]][1]; Q.append((r[0],r[1],v,r[3]))
    show(Q)
    for r in R[:16]: print(round(r[1]),ID[r[3]],BAA[r[3]].round(1),'h',r[2][12:15].astype(int),'view',(r[2][6]%6.283).round(3),r[2][7].round(3))
