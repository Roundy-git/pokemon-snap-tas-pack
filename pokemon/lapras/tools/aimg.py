import sys; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from oracle import *; import pickle,struct,math,random,json
O=pickle.load(open('rec4.p','rb')); ks=[int(k) for k in (sys.argv+["0"])[1].split(',')]; Y=eval(sys.argv[2]); P=eval(sys.argv[3])
def mod(rec,y,p): E=struct.unpack('>3f',rec[8:20]); at=(E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y)); return rec[:20]+struct.pack('>3f',*at)+rec[32:]
def base(rec): v=struct.unpack('>6f',rec[8:32]); d=[v[3+i]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
if __name__=='__main__':
    out=[]
    for k in ks:
        y0,p0=base(O[k][3]); Q=[(y,p) for p in P for y in Y]; R=prun([mod(O[k][3],y0+y,p0+p) for y,p in Q],n=4)
        G={q:r['score'] for q,r in zip(Q,R)}; b=max(G,key=G.get); print('n',k,O[k][0],O[k][1],'view',round(y0,4),round(p0,4),'best',G[b],b,flush=True)
        for p in P: print('%7.3f'%p,*['%4d'%G[y,p] for y in Y])
        out.append((k,G))
    pickle.dump(out,open('aimg_%s.p'%sys.argv[1].replace(',','_'),'wb'))
