import sys,os; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
print('S2 y',[(k,round(PP[1][k][1])) for k in range(176,206,3)],'S1',[(k,round(PP[0][k][1])) for k in range(130,164,3)],'S3',[(k,round(PP[2][k][1])) for k in range(155,197,4)])
R=[]
for f in ('R_fp.p','R_l2.p'):
    for r in pickle.load(open(f,'rb'))[:12]: R.append(r)
import fol
# build test cases: view of best with S2 at various k
base=pickle.load(open('R_l2.p','rb'))[0]; v0=base[2].copy(); v0[11]=v0[18]=0; row=np.array(base[4]['k'],'f8'); rows=[];
for k2 in (183,186,189,191,193,195,198): a=row.copy(); a[1]=k2; rows.append(a)
PA=np.array(rows*5); NBR=np.zeros((len(PA),24),'i4'); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24); opt(0,7,0)
F=[];S0=[]
for i in range(7): r=scp(i,v0); F.append(photo(v0,r)); S0.append(r)
Gm=prun(F,n=1)
def out(tag): print(tag,[(int(PA[i][1]),round(scp(i,v0)['s']),scp(i,v0)['o'][:3,3].tolist()) for i in range(7)])
print('game',[(int(PA[i][1]),g['score'],g['clr'][:3]) for i,g in enumerate(Gm)]); out('no water')
for yw in (-60,-40,-20,0,10,20,30):
    q=np.array([[[3000,yw,-5000],[6500,yw,-5000],[6500,yw,-1500]],[[3000,yw,-5000],[6500,yw,-1500],[3000,yw,-1500]]],'f4'); T2=np.concatenate([T_,q]).astype('f4').copy(); c2=np.concatenate([TC,[0,0]]).astype('u1').copy(); C.sett(T2.ctypes.data_as(fp),len(T2),c2.ctypes.data_as(bp)); out('water %d'%yw)
