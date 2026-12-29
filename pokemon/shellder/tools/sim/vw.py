# best view for a real photo record: vary yaw/pitch, score in the game's scorer
import sys,struct,math,pickle; sys.path.insert(0,'/srv/bz/score'); from score import prun
def setv(b,y,p):
    f=struct.unpack('>8f',b[:32]); e=f[2:5]; d=[20*math.cos(p)*math.sin(y),20*math.sin(p),20*math.cos(p)*math.cos(y)]; return b[:20]+struct.pack('>3f',*[e[i]+d[i] for i in range(3)])+b[32:]
def getv(b): f=struct.unpack('>8f',b[:32]); t=[f[5+i]-f[2+i] for i in range(3)]; return math.atan2(t[0],t[2]),math.asin(t[1]/math.sqrt(sum(x*x for x in t)))
def best(b,rng=.024,n=5,verbose=True):
    y0,p0=getv(b); G=[(y0+i*rng/2,p0+j*rng/2) for i in range(-n//2+1,n//2+1) for j in range(-n//2+1,n//2+1)]; S=prun([setv(b,*g) for g in G],n=1); O=sorted([(s['score'],s['same'],round(g[0],4),round(g[1],4)) for g,s in zip(G,S)],reverse=True); return (y0,p0),O
if __name__=='__main__':
    for t in sys.argv[1:]:
        d=pickle.load(open('/tmp/cl/st/live_%s.x'%t,'rb')); c,O=best(d['b'],.02,7); print(t,'now %.4f %.4f'%c,d['sc']['score'],'best',O[:7],flush=True)
