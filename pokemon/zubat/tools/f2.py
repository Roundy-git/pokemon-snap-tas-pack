from r1 import *
import zb
def ages(r):
    from oracle import getpk
    off=np.array([1000,0,6000.]); o={}
    for i in range(12):
        if struct.unpack('>I',r[0x20+24*i:0x24+24*i])[0]>>19!=41: continue
        g=getpk(r,i); p=np.array(g[1:4])-off; b=(1e9,)
        for j in range(3):
            q=zb.PA[j][:,:3]; d=np.hypot(q[:,0]-p[0],q[:,2]-p[2]); k=int(d.argmin())
            if d[k]<b[0]: b=(round(float(d[k]),1),j,k,round(float(q[k][1]-p[1]),1),i)
        o['HL HR LOW'.split()[b[1]]]=(b[2],'dip',b[3],'err',b[0],'slot',b[4])
    return o,'phase',getpk(r,o['LOW'][-1])[0]
if __name__=='__main__':
    tag,S=sys.argv[1:3]; e=start('f2'+tag,S); rs=[]
    for a in sys.argv[3:]:
        TR.clear(); a=[float(x) for x in a.split(',')]; r,last=run(e,S,*a,save='f2'+tag); rs.append(r); pickle.dump((list(TR),last,r,a,list(e.log)),open('f2_%s.p'%tag,'wb'))
        print(ages(r),'eye',[round(v,1) for v in struct.unpack('>3f',r[8:20])],flush=True)
    e.close(); from oracle import prun
    for r,o in zip(rs,prun(rs,n=2)): print('SCORE',o['score'],o['same'],o['clr'][:4],o['wide'][:4],'main id',struct.unpack('>I',r[0x20:0x24])[0]>>19,ages(r)[0])
