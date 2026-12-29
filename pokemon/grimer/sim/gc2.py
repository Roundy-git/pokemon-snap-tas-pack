import sys; LIBA='A' in sys.argv
s=open('/tmp/m/gms.py').read()
if not LIBA: s=s.replace('libgms.so','libgms3.so')
exec(s.split("if __name__")[0]); from multiprocessing import Pool; import time
FU=pickle.load(open('/tmp/m/FU.p','rb'))[1]; import struct
E0=struct.unpack('>6f',FU[8:32])
def init(p,gs,a,an=None):
    q=np.zeros(21); q[0]=fidx(p); E=eye(q)
    for i in range(4): 
        g=gs.get(i); q[5+4*i:9+4*i]=[g[0]-500,g[1]-4000,g[2],g[3]] if g else [0,0,0,-1]
    m=q[5+4*a:]; q[3]=math.atan2(m[0]-E[0],m[1]-E[2]); q[4]=math.atan2(GY[a]+110-E[1],math.hypot(m[0]-E[0],m[1]-E[2])); return q
def f(j):
    a,gs,p,w,use,s,it=j; v,x,q=anneal(a,use,fidx(p-w),fidx(p+w),it,s,init(p,gs,a)); return x,v,j,q
def show(x,a,q):
    w=score(a,q)[2]; print(' ',a,x,'p%.3f'%RK[int(q[0])],'dy%.0f'%q[2],'E',eye(q).round(),'clr',w[:,3].tolist(),'tot',w[:,2].tolist(),[(i+1,round(q[5+4*i]+500),round(q[6+4*i]+4000),round(q[7+4*i]%6.283,2),divmod(int(q[8+4*i]),36)) for i in range(4) if w[i,3]>3],flush=True)
if __name__=='__main__':
    B={0:(960,-300,0,5),1:(835,1400,0,5),2:(-200,2950,0,82)}; t=time.time(); J=[]
    for p in (1.25,1.3,1.34,1.36,1.38,1.42):
        for s in range(6): J.append((2,B,p,.04,7,s+1,4000))
    B4=dict(B); B4[3]=(1300,3600,0,5)
    for p in (1.36,1.45,1.55,1.65):
        for s in range(4): J.append((2,B4,p,.05,15,s+1,4000))
    with Pool(4) as P: R=P.map(f,J,chunksize=1)
    G={}
    for r in R: G.setdefault((r[2][2],r[2][4]),[]).append(r)
    for k,v in G.items(): print(k,sorted([r[0] for r in v])); r=max(v,key=lambda r:r[0]); show(r[0],2,r[3])
    pickle.dump(R,open('gc2%s.p'%('A' if LIBA else ''),'wb')); print(time.time()-t)
