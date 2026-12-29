import sys; import sr2; sys.modules['sr']=sr2
import s3; from s3 import *; from sr2 import *; s3.SM=1
def show(z,tag):
    g=geo(z); y0,p0=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; b=val(z,y0,p0,True); M=scene(z); e=tuple(a-b_ for a,b_ in zip(z.c.eye,z.c.vel)); r=None
    for k in range(3):
        s,m=compose('cave',z.c.blk,[M[k]]+[M[j] for j in range(3) if j!=k],e); q=fast(s,e,at_of(e,b[1],b[2]),m)
        if r is None or smt(q)>smt(r): r=q; kk=k
    print(tag,'guess',round(6300-g[0]),g[1],'picture',round(b[0]),r.total,'main',kk,'visible/total',[(r.clr[i],r.tot[i]) for i in range(3)],'aim off',round(b[1]-y0,3),round(b[2]-p0,3),'eye y',round(z.c.eye[1]))
    print('   ',[(round(math.hypot(v.x-e[0],v.z-e[2])),round(math.atan2(v.x-e[0],v.z-e[2])-b[1],2),round((v.yaw-math.atan2(v.x-e[0],v.z-e[2]))%6.283,2),round(v.at,1),round(v.y)) for v in z.v])
def ld(f,src=None): n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; return steps(w,o[1],o[2],o[3])[1]
if __name__=='__main__':
    o=pickle.load(open(glob.glob('best/06170*')[0],'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0; show(steps(w,o[1],o[2],o[3])[1],'old')
    for f in sorted(glob.glob('pool4/*.p'),reverse=True)[:3]+sorted(glob.glob('pool6/*.p'),reverse=True)[:3]: show(ld(f),f)
