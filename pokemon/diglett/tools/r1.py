from dl3 import *; import time
t0=time.time(); J=[];K=[]
def aim(p,y,pt):
    E=struct.unpack('>3f',p[8:20]); return setf(p,8,*E,E[0]+20*math.cos(pt)*math.sin(y),E[1]+20*math.sin(pt),E[2]+20*math.cos(pt)*math.cos(y))
if __name__=='__main__':
    for X in range(5446,5452):
        r=pickle.load(open('/srv/bz/nA20_%d.pk'%X,'rb'))[2][-1]; p=r[5]
        for y in np.arange(2.132,2.152,.0003125):
            for a in np.arange(.0240,.0254,.00018): J.append(aim(p,y,a)); K.append((X,round(y,5),round(a,5)))
    r=prun(J,n=4); print(len(J),round(time.time()-t0))
    for X in range(5446,5452):
        s=[z['score'] for k,z in zip(K,r) if k[0]==X]; print(X,{v:s.count(v) for v in sorted(set(s),reverse=True)[:5]}); print([k[1:]+(z['clr'][0],z['tot'][0]) for k,z in zip(K,r) if k[0]==X and z['score']>=3940][:14])
