from ph import *
import rs2
def torec(q,a,dy=0,dp=0):
    E=rs2.eye(q); P=[(o,5,q[8+4*i]-rs2.A0[5],*[float(v) for v in rs2.PATH[i][int(round(q[5+4*i])),:4]]) for i,o in enumerate((0x6030,0x8d30,0xba30))]
    return rec(dict(E=E,P=P),q[3]+dy,q[4]+dp,(0x6030,0x8d30,0xba30)[a])
if __name__=='__main__':
    R=[r for f in sys.argv[1].split(',') for r in pickle.load(open(f,'rb'))]; R.sort(key=lambda r:-r[0]); R=R[:int(sys.argv[2])]
    J=[(i,a,b) for i in range(len(R)) for a in (-.008,-.004,0,.004,.008) for b in (-.006,0,.006)]
    O=prun([torec(R[i][4],R[i][2],a,b) for i,a,b in J],n=4); B={}
    for (i,a,b),o in zip(J,O):
        if o['score']>B.get(i,(0,))[0]: B[i]=(o['score'],a,b,o['same'],o['clr'][:3],o['tot'][:3])
    for i in sorted(B,key=lambda i:-B[i][0])[:12]:
        q=R[i][4]; print(round(R[i][0]),B[i],'main',R[i][2],'p%.3f la%.2f'%(rs2.PR[int(q[0])],q[1]),[(int(round(q[5+4*j])),q[8+4*j]-rs2.A0[5]) for j in range(3)])
