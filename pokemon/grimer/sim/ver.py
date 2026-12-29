# score lineups with the game's own scorer, using the finished Muk photo as the container
import sys; sys.path[:0]=['/tmp/w/emu']; import oracle,struct,pickle,math,json,numpy as np
base=pickle.load(open('/tmp/m/FU.p','rb'))[1]
RL=np.array(json.load(open('/tmp/m/rail.json'))); RL=RL[np.r_[True,np.diff(RL[:,0])>1e-4]]; RP=RL[:,1:]
def eye(q):
    r=q[0]; i=int(r); f=r-i; E=RP[i]+f*(RP[i+1]-RP[i]); E=E.copy(); E[1]+=q[2]; return E
GY=[1000.,1000.,620.,730.]
def rec(q,main=2):
    p=bytearray(base); E=eye(q); y,t=q[3],q[4]; d=(math.sin(y)*math.cos(t),math.sin(t),math.cos(y)*math.cos(t))
    p[8:32]=struct.pack('>6f',*E,*[E[k]+20*d[k] for k in range(3)])
    for i in range(12): p[0x20+24*i:0x38+24*i]=struct.pack('>I5f',0xfff80000,0,0,0,0,0)
    o=[main]+[i for i in range(4) if i!=main and q[8+4*i]>=0]
    for s,i in enumerate(o):
        a,at=divmod(int(q[8+4*i]),36); p[0x20+24*s:0x38+24*s]=struct.pack('>I5f',(88<<19)|(a<<13)|(16 if a==2 else 0),at,q[5+4*i],GY[i],q[6+4*i],q[7+4*i])
    return bytes(p)
if __name__=='__main__':
    A,B=pickle.load(open('/tmp/m/g7.p','rb')); S=[a for a in A]+[b for b in B if b[1]>4000]
    R=oracle.prun([rec(np.array(s[3])) for s in S])
    for s,r in zip(S,R): print('sim',s[0],'real',r['score'],'same',r['same'],'clr',r['clr'][:4],'tot',r['tot'][:4],'ctr',r['ctr'][0])
