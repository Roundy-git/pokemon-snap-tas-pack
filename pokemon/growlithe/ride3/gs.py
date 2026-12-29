# gs.py N [dir] : best plans judged by the game's own scorer, aims in a grid round the simulator's best aim
from syn import *; import glob
if __name__=='__main__':
    N=int(sys.argv[1]); F=sorted(glob.glob((sys.argv[2] if len(sys.argv)>2 else 'pool2')+'/*.p'))[-N:] if (len(sys.argv)<=2 or 'pool2' in sys.argv[2]) else sorted(glob.glob(sys.argv[2]+'/*.p'))[:N]
    R=[];I=[]
    for f in F:
        n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4])
        if z.nrand or z.c.blk!=5: continue
        a=geo2(z); v=val(z,a[1],a[2],True); e=tuple(z.c.eye)
        for i in range(-3,4):
            for j in range(-3,4): R.append(rec(z,e,at_of(e,v[1]+.008*i,v[2]+.012*j))); I.append((f,v[0],i,j,r[1]))
    Q=prun(R,n=4); B={}
    for q,i in zip(Q,I):
        if q['score']>B.get(i[0],(0,))[0]: B[i[0]]=(q['score'],q['same'],i)
    for f,b in sorted(B.items(),key=lambda x:-x[1][0])[:12]: print(b[0],b[1],os.path.basename(f),'sim',b[2][1],'aim',b[2][2:4],len(b[2][4]),flush=True)
