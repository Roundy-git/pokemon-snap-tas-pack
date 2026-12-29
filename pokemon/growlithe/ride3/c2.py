from s3 import *
TBL=np.fromfile('tab.bin','<f4').reshape(2,121,12,3)
def one(f):
    n=os.path.basename(f).split('_')[1]; w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; r=pickle.load(open(f,'rb')); L,z=steps(w,*r[1:4]); geo(z); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value
    b=val(z,y,p); M=scene(z); e=tuple(z.c.eye); o=[]
    a=[math.atan2(m['pos'][0]-e[0],m['pos'][2]-e[2]) for m in M]; k=min(range(3),key=lambda i:abs(a[i]-b[1])); idx=[k]+[j for j in range(3) if j!=k]
    s,m=compose('volcano',z.c.blk,[M[j] for j in idx],e); q=fast(s,e,at_of(e,b[1],b[2]),m)
    for c,j in enumerate(idx):
        d=math.hypot(M[j]['pos'][0]-e[0],M[j]['pos'][2]-e[2]); v=z.v[j]; f_=int(((v.yaw-a[j])%(2*math.pi))/(2*math.pi)*12+.5)%12; T=TBL[int(v.st==SHAKE),min(119,int(v.at)),f_]
        o.append((SN[v.st],round(d),'rel',round((a[j]+T[2]*450/d-b[1]),3),'hw',round(T[1]*450/d,3),'px',round(T[0]*(450/d)**2),'real',q.clr[c],q.tot[c]))
    return round(6600+r[0]),round(b[0]),round(b[1]-y,3),round(b[2],3),o
if __name__=='__main__':
    F=sorted(glob.glob('pool/*.p'))[:8]
    with mp.Pool(2) as p:
        for r in p.imap(one,F): print(*r[:4]); [print('    ',*x) for x in r[4]]
