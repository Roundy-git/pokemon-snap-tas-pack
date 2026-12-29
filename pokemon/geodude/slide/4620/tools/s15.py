# best real-scored aim per photo moment of tolerance runs, plus how many aims within +-0.3 deg stay above 4,450
import sys; FF=sys.argv[1]; DT=eval(sys.argv[2]); sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
J=[];K=[]; rr=np.random.default_rng(1)
for nm,phs,t in pickle.load(open('/srv/bz/j/%s.p'%FF,'rb')):
    for dt,ph in phs:
        if dt not in DT: continue
        i=photo_info(ph); a=[g for g in i['g'] if g[2][2]<-1000]; b=[g for g in i['g'] if g[2][2]>-1000]
        if not a or not b: K.append((nm,dt,'only one')); K.pop(); print(nm,dt,'only one in view'); continue
        a,b=a[0],b[0]; E=i['E']; ph0=slot0(ph); z=best(E,(a[0],a[1],*a[2],a[3],0),(b[0],b[1],*b[2],b[3],0),500,0); y,p=z[2][3],z[2][4]
        for m in range(24): J.append(aim(ph0,E,y+(.005*rr.normal() if m else 0),p+(.005*rr.normal() if m else 0))); K.append((nm,dt,''))
R=prun(J); Z={}
for k,s in zip(K,R): Z.setdefault(k,[]).append(s['score'])
for k,v in Z.items(): print(*k,'best',max(v),'median',sorted(v)[len(v)//2])
